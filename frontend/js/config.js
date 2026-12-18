// Deployment API base for OncoInsight.
// api.js reads window.APP_CONFIG when present, so this file pins the
// frontend to the live Render backend in every environment, localhost
// included. The Render service is named hodgkin-risk-api — change the
// URL here if that service is ever renamed or moved.

window.APP_CONFIG = {
  API_BASE: "https://hodgkin-risk-api.onrender.com/api"
};
