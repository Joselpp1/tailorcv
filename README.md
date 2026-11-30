# TailorCV

Adapt your resume to any job posting with AI, **without inventing experience**.

Upload your resume (PDF) and a job posting. TailorCV rewrites and reorders what you already have so it matches the role, shows the gaps honestly and lets you download the result as `.docx` or `.pdf`, ready for ATS filters.

> 🚧 Work in progress. Target: first version in December 2026.

## Principles

- **No invented data**: every adapted line points to the exact phrase of the original resume it comes from.
- **Honest gaps**: requirements you don't meet are shown, never made up.
- **Privacy first**: files are processed in memory and never stored.

## Structure

- `backend/`: FastAPI + Pydantic + Gemini
- `frontend/`: React + TypeScript (coming soon)

The job posting extraction and anti-hallucination verification come from [job-extractor](https://github.com/Joselpp1/job-extractor), built first as a standalone project.