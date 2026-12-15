// Google Apps Script — logs website form submissions into the "BAM Website Leads" sheet.
// Setup: open the sheet > Extensions > Apps Script > paste this > Deploy > New deployment >
// type "Web app", Execute as "Me", Who has access "Anyone" > copy the Web app URL into SHEET_URL in js/main.js.
function doPost(e) {
  var p = (e && e.parameter) || {};
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  sheet.appendRow([
    new Date(),
    p.name || "",
    p.phone || "",
    p.email || "",
    p.city || "",
    p.service || "",
    p.message || "",
    p.page || ""
  ]);
  return ContentService.createTextOutput("ok");
}
