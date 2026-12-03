# Smart eCommerce Platform

## Deploy to Render

The repository includes a Render Blueprint (`render.yaml`) for two services:

- `ecommerce-api`: the Flask API, served with Gunicorn on Render's free web-service plan.
- `ecommerce-frontend`: the storefront, published as a static site. Its build copies the storefront into the site root and sets the API URL from the `API_BASE` environment variable.

The Blueprint does **not** create a database. The API expects an existing MySQL database and SMTP account. Those external services may have separate charges.

### Before deploying

1. Rotate any database or mail credentials that have ever been committed to this repository. `backend/.env` is excluded from new commits, but removing a file does not erase it from Git history.
2. Push this repository to GitHub and connect it to Render.
3. In Render, create a Blueprint from the repository and review the resources and plans before confirming. The API service is public; do not deploy it until its credentials and database network access are ready.
4. Provide the API service's MySQL settings (`DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) and mail credentials (`MAIL_USERNAME`, `MAIL_PASSWORD`) when prompted. These are marked `sync: false` so secrets are not stored in this file.
5. Set the static site's `API_BASE` to the API service's public HTTPS URL with `/api` appended (for example, `https://ecommerce-api.onrender.com/api`). If Render assigns a different service URL, use that URL instead. Redeploy the static site after changing it.
6. Confirm the MySQL server accepts connections from Render. Restrict its inbound rules to Render's published outbound IP ranges rather than opening port 3306 to the internet.

The Blueprint disables automatic deploys. Start a deploy from Render only after reviewing the selected services, plans, current pricing, external database costs, and the public exposure of the API. The included API plan is free and the static site has no compute plan; free-tier availability and limits can change. This repository does not contain enough information to estimate the ongoing cost of the external MySQL database or mail provider.

### Local checks

Install backend dependencies with `pip install -r backend/requirements.txt`, then check the Flask module with `python -m py_compile backend/app.py`. To test the static-site build, set `API_BASE` to an HTTPS backend URL ending in `/api` and run `python frontend/build_render.py`; the generated site is written to `frontend/build/`.
