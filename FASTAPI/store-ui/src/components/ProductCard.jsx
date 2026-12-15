import { motion } from 'framer-motion'

const EMOJI = { Grocery: '🥑', Home: '🏠', Electronics: '🎧', Beauty: '🧴', Clothing: '👕', Toys: '🧸' }
const HUES = [48, 162, 14, 200, 280, 100]

function hue(name = '') {
  let h = 0
  for (const c of name) h = (h * 31 + c.charCodeAt(0)) >>> 0
  return HUES[h % HUES.length]
}

export default function ProductCard({ product, onEdit, onDelete, index }) {
  const { name, description, price, stock, category, image_url } = product
  const status = stock === 0 ? 'out' : stock <= 5 ? 'low' : 'ok'
  const label = stock === 0 ? 'Sold out' : stock <= 5 ? `Only ${stock} left` : `${stock} in stock`

  return (
    <motion.article
      className="card"
      layout
      initial={{ opacity: 0, y: 24, scale: 0.96 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      exit={{ opacity: 0, scale: 0.85, transition: { duration: 0.2 } }}
      transition={{ type: 'spring', stiffness: 260, damping: 26, delay: Math.min(index * 0.04, 0.4) }}
      whileHover={{ y: -6 }}
    >
      <div className="card-media" style={{ '--h': hue(name) }}>
        {image_url ? (
          <img src={image_url} alt={name} loading="lazy" />
        ) : (
          <span className="card-emoji">{EMOJI[category] || '🛍️'}</span>
        )}
        <span className={`stock stock-${status}`}>{label}</span>
        <div className="card-actions">
          <button onClick={() => onEdit(product)} aria-label={`Edit ${name}`}>✎</button>
          <button className="danger" onClick={() => onDelete(product)} aria-label={`Delete ${name}`}>🗑</button>
        </div>
      </div>
      <div className="card-body">
        <p className="card-cat">{category || 'Uncategorised'}</p>
        <h3>{name}</h3>
        <p className="card-desc">{description}</p>
        <div className="card-foot">
          <strong className="price">₹{Number(price).toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</strong>
          <button className="btn-small" onClick={() => onEdit(product)}>Edit</button>
        </div>
      </div>
    </motion.article>
  )
}
