# HODLmind app build

This repository only builds the HODLmind desktop app. It takes the unchanged source of the open-source
notes app [Baalda](https://github.com/Hodlmind/baalda) (Apache-2.0) at one fixed version, runs the
scripts in `app/` over it (HODLmind name and pictures, a few small fixes), and builds it for Mac,
Windows and Linux. See `.github/workflows/build-app.yml`.

The app is invite-only: it works with a HODLmind account. Baalda's licence and notice travel inside the
app. This is not the official Baalda app and is not endorsed by the Baalda project.
