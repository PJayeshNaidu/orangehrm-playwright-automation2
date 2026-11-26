# Local example page

`index.html` is a synthetic form used by the sample scenarios. It changes only its own DOM and sends no network requests beyond loading this local page.

The suite command starts a temporary server on an available loopback port and stops it after execution. For manual inspection, `python -m http.server 8765 --bind 127.0.0.1 --directory reference` serves the page at `http://127.0.0.1:8765/index.html`.

