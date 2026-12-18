/* Deployment API base for OncoInsight.
   js/api.js reads window.APP_CONFIG before resolving API_BASE, so every
   page that loads api.js picks this up automatically. */

window.APP_CONFIG = {
  API_BASE: "https://hodgkin-api-v3.onrender.com/api"
};
