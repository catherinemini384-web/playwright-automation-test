import { Page, expect } from '@playwright/test';

export class AppPage {
  constructor(private page: Page) {}

 async login() {
  await this.page.goto('https://animated-gingersnap-8cf7f2.netlify.app/');

  await this.page.locator('input[id="username"]').fill('admin');
  await this.page.locator('input[id="password"]').fill('password123');

  await this.page.locator('button[type="submit"]').click();
}

  async goToSection(app: string) {
    await this.page.click(`text=${app}`);
  }

  async checkTask(column: string, task: string) {
    const columnBox = this.page.locator(`text=${column}`).locator('..');
    await expect(columnBox).toContainText(task);
  }

  async checkTags(task: string, tags: string[]) {
    const card = this.page.locator(`text=${task}`).locator('..');

    for (const tag of tags) {
      await expect(card).toContainText(tag);
    }
  }
}