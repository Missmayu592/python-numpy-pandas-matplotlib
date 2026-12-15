# Voltcart – React + Vite UI for your FastAPI products API

## Run
1. Start FastAPI:  `uvicorn main:app --reload`   (default http://127.0.0.1:8000)
2. In this folder:
   ```
   npm install
   npm run dev
   ```
3. Open http://localhost:5173

The dev server proxies `/api/*` to FastAPI (see `vite.config.js`), so CORS isn't an issue.
To use another backend URL, edit `target` in `vite.config.js`.

## Endpoints used
GET /products · POST /product · PUT /product?id= · DELETE /product{id}
