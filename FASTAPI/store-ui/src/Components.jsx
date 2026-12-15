import { useEffect, useState } from "react";
import { animate, motion, AnimatePresence } from "framer-motion";
import { iconFor, tileFor, money, stockState } from "./helpers.js";

export function Counter({ value, format = (v) => Math.round(v) }) {
  const [shown, setShown] = useState(0);
  useEffect(() => {
    const c = animate(shown, value, { duration: 0.9, ease: "easeOut", onUpdate: setShown });
    return () => c.stop();
    // eslint-disable-next-line
  }, [value]);
  return <>{format(shown)}</>;
}

export function ProductCard({ p, onEdit, onDelete, index }) {
  const [from, to] = tileFor(p.id);
  const s = stockState(p.quantity);
  return (
    <motion.article
      layout
      initial={{ opacity: 0, y: 24, scale: 0.96 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      exit={{ opacity: 0, scale: 0.8, rotate: -3, transition: { duration: 0.25 } }}
      transition={{ type: "spring", stiffness: 260, damping: 26, delay: Math.min(index, 8) * 0.04 }}
      whileHover={{ y: -6 }}
      className="card"
    >
      <div className="tile" style={{ background: `linear-gradient(135deg, ${from}, ${to})` }}>
        <span className="tile-ring" />
        <span className="tile-icon" style={{ animationDelay: `${(p.id % 5) * -0.8}s` }}>{iconFor(p.name)}</span>
        <span className={`badge ${s.tone}`}>{s.label}</span>
        <div className="card-actions">
          <button aria-label={`Edit ${p.name}`} onClick={() => onEdit(p)}>✎</button>
          <button aria-label={`Delete ${p.name}`} className="danger" onClick={() => onDelete(p)}>🗑</button>
        </div>
      </div>
      <div className="card-body">
        <div className="row">
          <h3>{p.name}</h3>
          <span className="price">{money(p.price)}</span>
        </div>
        <p className="desc">{p.description || "No description yet."}</p>
        <div className="stock">
          <div className="bar"><motion.i className={s.tone} initial={{ width: 0 }} animate={{ width: `${Math.min(100, p.quantity)}%` }} transition={{ duration: 0.8, delay: 0.2 }} /></div>
          <span>{p.quantity} units</span>
        </div>
      </div>
    </motion.article>
  );
}

export function SkeletonGrid() {
  return Array.from({ length: 6 }).map((_, i) => (
    <div className="card skeleton" key={i}><div className="tile" /><div className="card-body"><i /><i /><i /></div></div>
  ));
}

export function Modal({ children, onClose, title }) {
  useEffect(() => {
    const k = (e) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", k);
    return () => window.removeEventListener("keydown", k);
  }, [onClose]);
  return (
    <motion.div className="backdrop" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onMouseDown={onClose}>
      <motion.div
        role="dialog" aria-modal="true" aria-label={title} className="modal"
        initial={{ opacity: 0, y: 40, scale: 0.94 }} animate={{ opacity: 1, y: 0, scale: 1 }}
        exit={{ opacity: 0, y: 30, scale: 0.96 }} transition={{ type: "spring", stiffness: 320, damping: 28 }}
        onMouseDown={(e) => e.stopPropagation()}
      >
        {children}
      </motion.div>
    </motion.div>
  );
}

export function ProductForm({ initial, onSubmit, onClose, busy }) {
  const editing = !!initial;
  const [f, setF] = useState({
    name: initial?.name ?? "", description: initial?.description ?? "",
    price: initial?.price ?? "", quantity: initial?.quantity ?? "",
  });
  const [err, setErr] = useState({});
  const set = (k) => (e) => setF({ ...f, [k]: e.target.value });

  const submit = (e) => {
    e.preventDefault();
    const er = {};
    if (!f.name.trim()) er.name = "Enter a product name.";
    if (f.price === "" || Number(f.price) < 0) er.price = "Enter a price of 0 or more.";
    if (f.quantity === "" || !Number.isInteger(Number(f.quantity)) || Number(f.quantity) < 0) er.quantity = "Enter a whole number of 0 or more.";
    setErr(er);
    if (Object.keys(er).length) return;
    onSubmit({ name: f.name.trim(), description: f.description.trim(), price: Number(f.price), quantity: Number(f.quantity) });
  };

  return (
    <form onSubmit={submit} noValidate>
      <div className="modal-head">
        <span className="modal-icon">{iconFor(f.name)}</span>
        <h2>{editing ? "Edit product" : "Add product"}</h2>
      </div>
      <label>Name<input autoFocus value={f.name} onChange={set("name")} placeholder="e.g. Wireless headphones" />{err.name && <em>{err.name}</em>}</label>
      <label>Description<textarea rows="3" value={f.description} onChange={set("description")} placeholder="What makes it worth buying?" /></label>
      <div className="two">
        <label>Price (USD)<input type="number" step="0.01" value={f.price} onChange={set("price")} placeholder="0.00" />{err.price && <em>{err.price}</em>}</label>
        <label>Quantity<input type="number" value={f.quantity} onChange={set("quantity")} placeholder="0" />{err.quantity && <em>{err.quantity}</em>}</label>
      </div>
      <div className="modal-foot">
        <button type="button" className="btn ghost" onClick={onClose}>Cancel</button>
        <button className="btn primary" disabled={busy}>{busy ? "Saving…" : editing ? "Save changes" : "Add product"}</button>
      </div>
    </form>
  );
}

export function Toasts({ items }) {
  return (
    <div className="toasts">
      <AnimatePresence>
        {items.map((t) => (
          <motion.div key={t.id} layout className={`toast ${t.tone}`}
            initial={{ opacity: 0, x: 60 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: 60 }}>
            {t.tone === "error" ? "⚠️" : "✅"} {t.text}
          </motion.div>
        ))}
      </AnimatePresence>
    </div>
  );
}
