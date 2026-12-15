import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'

const CATEGORIES = ['Grocery', 'Home', 'Electronics', 'Beauty', 'Clothing', 'Toys']
const EMPTY = { name: '', description: '', price: '', stock: '', category: 'Grocery', image_url: '' }

export default function ProductDrawer({ product, onClose, onSave }) {
  const editing = Boolean(product)
  const [form, setForm] = useState(EMPTY)
  const [errors, setErrors] = useState({})
  const [saving, setSaving] = useState(false)

  useEffect(() => {
    setForm(product ? { ...EMPTY, ...product } : EMPTY)
    setErrors({})
  }, [product])

  useEffect(() => {
    const onKey = (e) => e.key === 'Escape' && onClose()
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])

  const set = (k) => (e) => setForm((f) => ({ ...f, [k]: e.target.value }))

  function validate() {
    const e = {}
    if (!form.name.trim()) e.name = 'Enter a product name'
    if (form.price === '' || Number(form.price) < 0) e.price = 'Enter a price of 0 or more'
    if (form.stock === '' || !Number.isInteger(Number(form.stock)) || Number(form.stock) < 0) e.stock = 'Enter a whole number of 0 or more'
    setErrors(e)
    return Object.keys(e).length === 0
  }

  async function submit(ev) {
    ev.preventDefault()
    if (!validate()) return
    setSaving(true)
    try {
      await onSave({
        name: form.name.trim(),
        description: form.description.trim(),
        price: Number(form.price),
        stock: Number(form.stock),
        category: form.category,
        image_url: form.image_url.trim(),
      })
    } finally {
      setSaving(false)
    }
  }

  return (
    <>
      <motion.div className="backdrop" onClick={onClose} initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} />
      <motion.aside
        className="drawer"
        role="dialog"
        aria-label={editing ? 'Edit product' : 'Add product'}
        initial={{ x: '100%' }}
        animate={{ x: 0 }}
        exit={{ x: '100%' }}
        transition={{ type: 'spring', stiffness: 300, damping: 34 }}
      >
        <header>
          <h2>{editing ? 'Edit product' : 'Add a product'}</h2>
          <button className="icon-btn" onClick={onClose} aria-label="Close">✕</button>
        </header>
        <form onSubmit={submit} noValidate>
          <label>Name
            <input value={form.name} onChange={set('name')} autoFocus placeholder="e.g. Oat milk, 1L" />
            {errors.name && <span className="err">{errors.name}</span>}
          </label>
          <label>Description
            <textarea rows="3" value={form.description} onChange={set('description')} placeholder="One or two lines shoppers will read" />
          </label>
          <div className="row">
            <label>Price (₹)
              <input type="number" step="0.01" min="0" value={form.price} onChange={set('price')} />
              {errors.price && <span className="err">{errors.price}</span>}
            </label>
            <label>Stock
              <input type="number" min="0" value={form.stock} onChange={set('stock')} />
              {errors.stock && <span className="err">{errors.stock}</span>}
            </label>
          </div>
          <label>Category
            <select value={form.category} onChange={set('category')}>
              {[...new Set([...CATEGORIES, form.category])].map((c) => <option key={c}>{c}</option>)}
            </select>
          </label>
          <label>Image URL <small>(optional)</small>
            <input value={form.image_url} onChange={set('image_url')} placeholder="https://…" />
          </label>
          <div className="drawer-foot">
            <button type="button" className="btn ghost" onClick={onClose}>Cancel</button>
            <button type="submit" className="btn" disabled={saving}>
              {saving ? <span className="spinner" /> : editing ? 'Save changes' : 'Add product'}
            </button>
          </div>
        </form>
      </motion.aside>
    </>
  )
}
