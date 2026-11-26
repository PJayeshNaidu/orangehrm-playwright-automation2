import json
import os
from glob import iglob
from string import punctuation
from typing import List, Dict, Any, Callable, Optional
from dotenv import load_dotenv

load_dotenv()


class FileProcessor:
    """
    A generalized file processor for loading, filtering, and transforming files.
    """

    def __init__(self, root_path: str):
        """
        Initialize the file processor with a root directory path.

        Args:
            root_path: Path to the root directory
        """
        self.root_path = root_path

    def find_files(self, pattern: str = "**/*", file_filter: Optional[Callable[[str], bool]] = None) -> List[str]:
        """
        Find files matching a pattern and optional filter function.

        Args:
            pattern: Glob pattern for file search
            file_filter: Optional function to filter file paths

        Returns:
            List of file paths matching criteria
        """
        search_pattern = os.path.join(self.root_path, pattern)
        all_files = [f for f in iglob(search_pattern, recursive=True) if os.path.isfile(f)]

        if file_filter:
            return [f for f in all_files if file_filter(f)]

        return all_files

    def load_json(self, filepath: str) -> Optional[Dict[str, Any]]:
        """
        Load a JSON file.

        Args:
            filepath: Path to JSON file

        Returns:
            Parsed JSON data as dictionary, or None if file is invalid
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            print(f"Warning: Invalid JSON in {filepath}: {str(e)[:100]}")
            return None
        except Exception as e:
            print(f"Warning: Could not load {filepath}: {str(e)[:100]}")
            return None

    def remove_keys_by_suffix(self, data: Dict[str, Any], suffix: str) -> Dict[str, Any]:
        """
        Remove key-value pairs where keys end with the specified suffix.

        Args:
            data: Dictionary to process
            suffix: Suffix to match at the end of keys

        Returns:
            Filtered dictionary
        """
        updated_data = {}

        for key, value in data.items():
            if key.endswith(suffix):
                continue

            if isinstance(value, list):
                filtered_list = self._filter_list_by_suffix(value, suffix)
                if filtered_list:
                    updated_data[key] = filtered_list

            elif isinstance(value, dict):
                filtered_dict = {k: v for k, v in value.items() if not k.endswith(suffix)}
                if filtered_dict:
                    updated_data[key] = filtered_dict

            else:
                updated_data[key] = value

        return updated_data

    def _filter_list_by_suffix(self, items: List, suffix: str) -> List:
        """
        Filter list items, removing keys ending with suffix from dictionaries.

        Args:
            items: List of items to filter
            suffix: Suffix to match at the end of keys

        Returns:
            Filtered list
        """
        filtered_list = []

        for item in items:
            if isinstance(item, dict):
                filtered_dict = {k: v for k, v in item.items() if not k.endswith(suffix)}
                if filtered_dict:
                    filtered_list.append(filtered_dict)
            else:
                filtered_list.append(item)

        return filtered_list

    def apply_transformations(self, data: Any, transformations: List[Callable]) -> Any:
        """
        Apply a series of transformation functions to data.

        Args:
            data: Data to transform
            transformations: List of transformation functions

        Returns:
            Transformed data
        """
        result = data
        for transform in transformations:
            result = transform(result)
        return result

    def process_files(self,
                      filepaths: List[str],
                      loader: Callable[[str], Any],
                      transformations: List[Callable] = None) -> List[Any]:
        """
        Process multiple files with a loader and optional transformations.

        Args:
            filepaths: List of file paths to process
            loader: Function to load each file
            transformations: Optional list of transformation functions

        Returns:
            List of processed data
        """
        results = []
        transformations = transformations or []

        for filepath in filepaths:
            data = loader(filepath)
            # Skip if loader returned None (e.g., invalid JSON)
            if data is None:
                continue
            data = self.apply_transformations(data, transformations)
            results.append(data)

        return results


def find_analysis_files(root_path: str,removepunctuation=False) -> List[str]:
    """
    Find and process analysis JSON files, removing specified keys and punctuation.

    This function uses the FileProcessor class to:
    1. Find functional_doc_analysis.json and analysis.json files
    2. Remove specific keys from each file type
    3. Remove punctuation from the final string representation

    Args:
        root_path: Path to the hierarchical_docs directory

    Returns:
        List of processed JSON documents as strings with punctuation removed
    """
    processor = FileProcessor(root_path)

    # Define keys to exclude for each file type
    functional_exclude_keys_env = os.getenv('FUNCTIONAL_EXCLUDE_KEY')
    functional_exclude_keys = functional_exclude_keys_env.split(',') if functional_exclude_keys_env else []

    # analysis_exclude_keys = os.getenv('ANALYSIS_EXCLUDE_KEY').split(',')

    # Find all analysis files
    functional_files = processor.find_files(
        pattern="**/*",
        file_filter=lambda f: f.endswith('functional_doc_analysis.json')
    )

    # Also look for endpoint and page detail files in the root path
    endpoint_files = processor.find_files(
        pattern="**/*",
        file_filter=lambda f: f.endswith('endpoint_details.json')
    )

    page_files = processor.find_files(
        pattern="**/*",
        file_filter=lambda f: f.endswith('page_details.json')
    )


    # analysis_files = [root_path+"/analysis.json"]

    # Define transformation functions
    def remove_functional_keys(data):
        result = data
        for key in functional_exclude_keys:
            result = processor.remove_keys_by_suffix(result, key)
        return result

    # def remove_analysis_keys(data):
    #     result = data
    #     for key in analysis_exclude_keys:
    #         result = processor.remove_keys_by_suffix(result, key)
    #     return result

    def remove_punctuation(data):
        text = str(data)
        return ''.join([ch for ch in text if ch not in punctuation])
    # Process functional files
    if removepunctuation:
        functional_docs = processor.process_files(
            functional_files,
            loader=processor.load_json,
            transformations=[remove_functional_keys, remove_punctuation]
        )
    else:
        functional_docs = processor.process_files(
            functional_files,
            loader=processor.load_json,
            transformations=[remove_functional_keys]
        )

    # Process endpoint and page files (no key removal by default)
    if removepunctuation:
        endpoint_docs = processor.process_files(
            endpoint_files,
            loader=processor.load_json,
            transformations=[remove_punctuation]
        )

        page_docs = processor.process_files(
            page_files,
            loader=processor.load_json,
            transformations=[remove_punctuation]
        )
    else:
        endpoint_docs = processor.process_files(
            endpoint_files,
            loader=processor.load_json,
            transformations=[]
        )

        page_docs = processor.process_files(
            page_files,
            loader=processor.load_json,
            transformations=[]
        )

    # Combine results: functional docs first, then endpoints and pages
    return functional_docs + endpoint_docs + page_docs


def main():
    """
    Main entry point for the script.
    """
    # Update this path to your actual directory
    root_directory = os.getenv('PATH_TO_DOCS')

    documents = find_analysis_files(root_directory,True)

    for doc in documents:
        print(doc)
        print()  # Add blank line between documents


if __name__ == "__main__":
    main()