import { test } from '@playwright/test';
import { AppPage } from '../pages/appPage';
import testData from '../data/testData.json';

test.describe('Data Driven Tests', () => {

  test.beforeEach(async ({ page }) => {
    const app = new AppPage(page);
    await app.login();
  });

  for (const data of testData) {

    test(`Check: ${data.task}`, async ({ page }) => {

      const app = new AppPage(page);

      console.log(`Running test for: ${data.task}`);

      await app.goToSection(data.app);
      await app.checkTask(data.column, data.task);
      await app.checkTags(data.task, data.tags);

    });

  }

});