/* Deployment API base for OncoInsight.
   This file is loaded by js/api.js before it resolves API_BASE, so every
   page that includes api.js picks it up automatically — no per-page script
   tag needed. It is a plain script (not a module) so it must run before
   api.js; api.js injects it synchronously if it has not run yet. */

window.APP_CONFIG = {
  API_BASE: "https://hodgkin-risk-api.onrender.com/api"
};
