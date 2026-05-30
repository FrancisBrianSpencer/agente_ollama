"use client";
import { useState } from "react";
import { api } from "../services/api";

export default function Home() {
  const [prompt,setPrompt] = useState("");
  const [response,setResponse] = useState("");

  async function sendPrompt() {
    const result = await api.post("/chat",{prompt});
    setResponse(result.data.response);
  }

  return (
    <main style={{padding:"2rem"}}>
      <h1>Agente Reportador</h1>
      <textarea value={prompt} onChange={(e)=>setPrompt(e.target.value)} rows={8} cols={80}/>
      <br/>
      <button onClick={sendPrompt}>Enviar</button>
      <pre>{response}</pre>
    </main>
  );
}