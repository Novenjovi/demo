Angular 15 frontend scaffold migrated from React UI and adaptive platform.

What I did (best-effort):
- Created an Angular 15 project scaffold (minimal) with routing and core pages.
- Copied basic CSS from the sample-run-main React project.
- Implemented ApiService that mirrors src/services/api.js from the original React app to connect to the main backend and the AI service via environment URLs.

Important:
- This is a migration skeleton. You will still need to refine component templates to match the React UI exactly (the JSX files are available in sample-run-main/src/components).
- To run locally:
  1. npm install
  2. npx ng serve --open
