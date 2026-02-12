import React, {useEffect, useState} from 'react'

type Complaint = any

export default function Home(){
  const [feed,setFeed] = useState<Complaint[]>([])
  useEffect(()=>{
    fetch('/api/complaints/').then(r=>r.json()).then(data=>setFeed(data))
  },[])
  return (
    <div className="home">
      <h2>Public Feed</h2>
      <div className="feed">
        {feed && feed.map((c:any)=> (
          <div key={c.id} className="card">
            <div className="media">{c.media && <img src={c.media} alt="media" />}</div>
            <div className="meta">{c.department && c.department.name} — {c.latitude},{c.longitude}</div>
            <p>{c.description}</p>
          </div>
        ))}
      </div>
    </div>
  )
}
