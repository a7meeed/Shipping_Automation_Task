const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  
  // Get absolute path to the HTML file
  const htmlPath = path.resolve(__dirname, 'documentation.html');
  const fileUrl = `file:///${htmlPath.replace(/\\/g, '/')}`;
  
  console.log(`Loading HTML from: ${fileUrl}`);
  await page.goto(fileUrl, { waitUntil: 'networkidle' });
  
  const pdfPath = path.resolve(__dirname, 'Amazon_Egypt_Test_Automation_Documentation.pdf');
  console.log(`Generating PDF at: ${pdfPath}`);
  
  await page.pdf({
    path: pdfPath,
    format: 'A4',
    printBackground: true,
    margin: { top: '20px', right: '20px', bottom: '20px', left: '20px' }
  });
  
  await browser.close();
  console.log('PDF Generation Complete!');
})();
