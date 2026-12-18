// Deployment API base for OncoInsight.
// api.js reads window.APP_CONFIG when present, so this file pins the
// frontend to the live Render backend in every environment, localhost
// included. Change API_BASE here if the backend URL ever moves.

window.APP_CONFIG = {
  API_BASE: "https://hodgkin-api.onrender.com/api"
};
