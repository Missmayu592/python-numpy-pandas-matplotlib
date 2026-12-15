import { useState } from 'react'
import { motion } from 'framer-motion'

export default function ConfirmModal({ product, onCancel, onConfirm }) {
  const [busy, setBusy] = useState(false)
  return (
    <>
      <motion.div className="backdrop" onClick={onCancel} initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} />
      <motion.div
        className="modal"
        role="alertdialog"
        initial={{ opacity: 0, scale: 0.9, y: 20 }}
        animate={{ opacity: 1, scale: 1, y: 0 }}
        exit={{ opacity: 0, scale: 0.9, y: 20 }}
        transition={{ type: 'spring', stiffness: 380, damping: 28 }}
      >
        <div className="modal-icon">🗑</div>
        <h3>Delete “{product.name}”?</h3>
        <p>This removes the product from your store. You can’t undo this.</p>
        <div className="modal-actions">
          <button className="btn ghost" onClick={onCancel}>Keep product</button>
          <button className="btn danger" disabled={busy} onClick={async () => { setBusy(true); await onConfirm(); }}>
            {busy ? <span className="spinner" /> : 'Delete product'}
          </button>
        </div>
      </motion.div>
    </>
  )
}
