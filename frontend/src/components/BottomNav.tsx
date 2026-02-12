import React from 'react'

export default function BottomNav({onNavigate}:{onNavigate:(v:'home'|'complaint'|'violence'|'dashboard')=>void}){
  return (
    <nav className="bottom-nav">
      <button onClick={()=>onNavigate('home')}>Home</button>
      <button onClick={()=>onNavigate('complaint')}>Complaint</button>
      <button onClick={()=>onNavigate('violence')}>Violence</button>
      <button onClick={()=>onNavigate('dashboard')}>Dashboard</button>
    </nav>
  )
}
