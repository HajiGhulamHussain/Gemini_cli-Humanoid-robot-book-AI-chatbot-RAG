# Quickstart: Building the Docusaurus Web Book

**Date**: 2025-12-18

This `quickstart.md` provides instructions for setting up the local Docusaurus development environment and previewing the content, including the "Photorealistic Simulation and Synthetic Data Generation" chapter.

## 1. Prerequisites

- Node.js (v18 or later)
- npm (v8 or later)
- Git

## 2. Clone the Repository

If you haven't already, clone the main repository:

```bash
git clone [repository-url]
cd humanoid-robot-book
```

## 3. Install Docusaurus Dependencies

Navigate to the root of the project and install the necessary Node.js packages:

```bash
npm install
```

## 4. Start Local Development Server

To preview the book locally, including any changes you make to the Markdown content (like `docs/isaac-sim-synthetic-data.md`), start the Docusaurus development server:

```bash
npm start
```

This will open a new browser window at `http://localhost:3000/` (or another available port). The server will hot-reload any changes you make to the content or Docusaurus configuration.

## 5. Build the Static Site

To generate the static HTML, CSS, and JavaScript files for deployment, run:

```bash
npm run build
```

The generated static files will be placed in the `build/` directory.

## 6. Accessing the Chapter

Once the local development server is running, you can navigate to the "Photorealistic Simulation and Synthetic Data Generation" chapter. The exact URL will depend on the Docusaurus sidebar configuration, but typically it would be something like:

`http://localhost:3000/docs/isaac-sim-synthetic-data`

**Note**: Ensure that `isaac-sim-synthetic-data.md` is correctly linked in `sidebars.js` for proper navigation within the Docusaurus site.
