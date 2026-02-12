import React, {useEffect, useState} from 'react'

export default function AuthorityDashboard(){
  const [newComplaints,setNew] = useState<any[]>([])
  const [pending,setPending] = useState<any[]>([])

  const token = localStorage.getItem('token')

  useEffect(()=>{
    if(!token) return
    fetch('/api/complaints/authority/new/', { headers: { Authorization: `Bearer ${token}` } }).then(r=>r.json()).then(d=>setNew(d))
    fetch('/api/complaints/authority/pending/', { headers: { Authorization: `Bearer ${token}` } }).then(r=>r.json()).then(d=>setPending(d))
  },[token])

  const accept = async (id:number)=>{
    await fetch(`/api/complaints/${id}/accept/`, { method: 'POST', headers: { Authorization: `Bearer ${token}` } })
    setNew(newComplaints.filter(c=>c.id!==id))
  }

  return (
    <div style={{padding:12}}>
      <h3>Authority Dashboard</h3>
      <section>
        <h4>New Complaints</h4>
        {newComplaints.length===0? <div>No new complaints</div> : newComplaints.map(c=> (
          <div key={c.id} style={{border:'1px solid #ddd', padding:8, margin:6}}>
            <div>{c.description}</div>
            <div>{c.media_url}</div>
            <button onClick={()=>accept(c.id)}>Accept</button>
          </div>
        ))}
      </section>
      <section>
        <h4>Pending Work</h4>
        {pending.length===0? <div>No pending work</div> : pending.map(c=> (
          <div key={c.id} style={{border:'1px solid #ddd', padding:8, margin:6}}>
            <div>{c.description}</div>
            <div>Due: TBD</div>
          </div>
        ))}
      </section>
    </div>
  )
}
