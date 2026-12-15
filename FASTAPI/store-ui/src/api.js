const BASE = "/api";

async function request(path, options = {}) {
  let res;
  try {
    res = await fetch(BASE + path, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
  } catch {
    throw new Error("Can't reach FastAPI. Make sure it is running on port 8000.");
  }
  if (!res.ok) {
    let msg = `Request failed (${res.status})`;
    try {
      const d = await res.json();
      if (d.detail) msg = typeof d.detail === "string" ? d.detail : d.detail.map((x) => x.msg).join(", ");
    } catch {}
    throw new Error(msg);
  }
  const data = await res.json();
  // Your API answers 200 with a plain "not found" string, so treat that as an error.
  if (typeof data === "string" && /not found/i.test(data)) throw new Error(data);
  return data;
}

export const api = {
  list: () => request("/products"),
  get: (id) => request(`/product/${id}`),
  create: (p) => request("/product", { method: "POST", body: JSON.stringify(p) }),
  update: (id, p) => request(`/product?id=${id}`, { method: "PUT", body: JSON.stringify(p) }),
  // Your route is declared as "/product{id}" (no slash), so the URL is /product5
  remove: (id) => request(`/product${id}`, { method: "DELETE" }),
};
