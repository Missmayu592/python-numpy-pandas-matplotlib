import { useCallback, useEffect, useMemo, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { api } from "./api.js";
import { money } from "./helpers.js";
import { Counter, ProductCard, SkeletonGrid, Modal, ProductForm, Toasts } from "./Components.jsx";

export default function App() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [sort, setSort] = useState("newest");
  const [modal, setModal] = useState(null); // {mode:'form', product?} | {mode:'delete', product}
  const [busy, setBusy] = useState(false);
  const [toasts, setToasts] = useState([]);

  const toast = (text, tone = "ok") => {
    const id = Date.now() + Math.random();
    setToasts((t) => [...t, { id, text, tone }]);
    setTimeout(() => setToasts((t) => t.filter((x) => x.id !== id)), 3200);
  };

  const load = useCallback(async () => {
    setError("");
    try {
      const data = await api.list();
      setProducts(Array.isArray(data) ? data : []);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  }, []);
  useEffect(() => { load(); }, [load]);

  const visible = useMemo(() => {
    const q = query.trim().toLowerCase();
    const list = products.filter((p) => !q || `${p.name} ${p.description}`.toLowerCase().includes(q));
    const by = {
      newest: (a, b) => b.id - a.id,
      priceAsc: (a, b) => a.price - b.price,
      priceDesc: (a, b) => b.price - a.price,
      stock: (a, b) => a.quantity - b.quantity,
      name: (a, b) => a.name.localeCompare(b.name),
    }[sort];
    return [...list].sort(by);
  }, [products, query, sort]);

  const stats = useMemo(() => ({
    count: products.length,
    units: products.reduce((s, p) => s + p.quantity, 0),
    value: products.reduce((s, p) => s + p.price * p.quantity, 0),
    low: products.filter((p) => p.quantity <= 5).length,
  }), [products]);

  const save = async (data) => {
    setBusy(true);
    try {
      if (modal.product) {
        await api.update(modal.product.id, { id: modal.product.id, ...data });
        toast(`${data.name} updated`);
      } else {
        const id = products.reduce((m, p) => Math.max(m, p.id), 0) + 1;
        await api.create({ id, ...data });
        toast(`${data.name} added`);
      }
      setModal(null);
      await load();
    } catch (e) { toast(e.message, "error"); }
    finally { setBusy(false); }
  };

  const remove = async () => {
    setBusy(true);
    const { product } = modal;
    try {
      await api.remove(product.id);
      setProducts((ps) => ps.filter((p) => p.id !== product.id));
      toast(`${product.name} deleted`);
      setModal(null);
    } catch (e) { toast(e.message, "error"); }
    finally { setBusy(false); }
  };

  return (
    <>
      <header className="top">
        <div className="brand"><span className="bolt">⚡</span> Voltcart</div>
        <div className="search">
          <span>🔍</span>
          <input value={query} onChange={(e) => setQuery(e.target.value)} placeholder="Search products" aria-label="Search products" />
        </div>
        <button className="btn primary" onClick={() => setModal({ mode: "form" })}>+ Add product</button>
      </header>

      <main>
        <section className="hero">
          <motion.h1 initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.6 }}>
            Your shelves, <span className="slide">live.</span>
          </motion.h1>
          <p>Add, edit and remove products. Every change goes straight to your FastAPI backend.</p>
          <div className="stats">
            {[
              ["Products", <Counter value={stats.count} />],
              ["Units on hand", <Counter value={stats.units} />],
              ["Inventory value", <Counter value={stats.value} format={money} />],
              ["Low stock", <Counter value={stats.low} />],
            ].map(([label, val], i) => (
              <motion.div key={label} className="stat" initial={{ opacity: 0, y: 16 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.15 + i * 0.07 }}>
                <b>{val}</b><span>{label}</span>
              </motion.div>
            ))}
          </div>
        </section>

        <div className="toolbar">
          <h2>All products <small>{visible.length}</small></h2>
          <label className="sort">Sort by
            <select value={sort} onChange={(e) => setSort(e.target.value)}>
              <option value="newest">Newest</option>
              <option value="name">Name</option>
              <option value="priceAsc">Price: low to high</option>
              <option value="priceDesc">Price: high to low</option>
              <option value="stock">Stock: lowest first</option>
            </select>
          </label>
        </div>

        {error ? (
          <div className="empty">
            <div className="big">🔌</div>
            <h3>Couldn't load products</h3>
            <p>{error}</p>
            <button className="btn primary" onClick={() => { setLoading(true); load(); }}>Try again</button>
          </div>
        ) : (
          <div className="grid">
            {loading ? <SkeletonGrid /> : (
              <AnimatePresence mode="popLayout">
                {visible.map((p, i) => (
                  <ProductCard key={p.id} p={p} index={i}
                    onEdit={(product) => setModal({ mode: "form", product })}
                    onDelete={(product) => setModal({ mode: "delete", product })} />
                ))}
              </AnimatePresence>
            )}
          </div>
        )}

        {!loading && !error && visible.length === 0 && (
          <div className="empty">
            <div className="big">🛍️</div>
            <h3>{products.length ? "No products match your search" : "Your store is empty"}</h3>
            <p>{products.length ? "Try a different word." : "Add your first product to put it on the shelf."}</p>
            {!products.length && <button className="btn primary" onClick={() => setModal({ mode: "form" })}>+ Add product</button>}
          </div>
        )}
      </main>

      <AnimatePresence>
        {modal?.mode === "form" && (
          <Modal key="form" title="Product form" onClose={() => setModal(null)}>
            <ProductForm initial={modal.product} onSubmit={save} onClose={() => setModal(null)} busy={busy} />
          </Modal>
        )}
        {modal?.mode === "delete" && (
          <Modal key="del" title="Delete product" onClose={() => setModal(null)}>
            <div className="confirm">
              <div className="big">🗑️</div>
              <h2>Delete {modal.product.name}?</h2>
              <p>This removes it from your store for good.</p>
              <div className="modal-foot">
                <button className="btn ghost" onClick={() => setModal(null)}>Keep it</button>
                <button className="btn danger-solid" disabled={busy} onClick={remove}>{busy ? "Deleting…" : "Delete product"}</button>
              </div>
            </div>
          </Modal>
        )}
      </AnimatePresence>
      <Toasts items={toasts} />
    </>
  );
}
