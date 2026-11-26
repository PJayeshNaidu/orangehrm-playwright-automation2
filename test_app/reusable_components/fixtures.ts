import { test as base } from 'playwright-bdd';
import {
    Button,
    Card,
    Dropdown,
    Input,
    Table
} from './index';

type Components = {
    button: Button;
    card: Card;
    dropdown: Dropdown;
    input: Input;
    table: Table;
}

export const test = base.extend<
    Components
>({
    button: async ({ page }, use) => {
        await use(new Button(page));
    },
    card: async ({ page }, use) => {
        await use(new Card(page));
    },
    dropdown: async ({ page }, use) => {
        await use(new Dropdown(page));
    },
    input: async ({ page }, use) => {
        await use(new Input(page));
    },
    table: async ({ page }, use) => {
        await use(new Table(page));
    }
})
