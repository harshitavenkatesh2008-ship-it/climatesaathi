import { createRoot } from 'react-dom/client'
import { BrowserRouter, Route, Routes } from 'react-router-dom'
import HealthPage from './pages/HealthPage.jsx'
import './index.css'

createRoot(document.getElementById('root')).render(
  <BrowserRouter>
    <Routes>
      <Route path="/" element={<HealthPage />} />
      <Route path="/report" element={<main className="p-6">Report page coming soon</main>} />
    </Routes>
  </BrowserRouter>,
)
