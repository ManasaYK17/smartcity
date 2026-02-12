import React, {useEffect, useState} from 'react'

export default function PoliceDashboard(){
  const [alerts,setAlerts] = useState<any[]>([])
  const token = localStorage.getItem('token')

  useEffect(()=>{
    if(!token) return
    fetch('/api/police/violence-alerts/', { headers: { Authorization: `Bearer ${token}` } }).then(r=>r.json()).then(d=>setAlerts(d.alerts || []))
  },[token])

  return (
    <div style={{padding:12}}>
      <h3>Police Dashboard</h3>
      {alerts.length===0? <div>No alerts</div> : alerts.map(a=> (
        <div key={a.id} style={{border:'1px solid #ddd', padding:8, margin:6}}>
          <div>Confidence: {a.confidence}</div>
          <div>Location: {a.latitude}, {a.longitude}</div>
        </div>
      ))}
    </div>
  )
}
