import logo from './logo.svg';
import { useState } from 'react';
import './App.css';

function App() {
  const [question, setQuestion] = useState("");
  
  const [answer, setAnswer] = useState("Sozuki's answer will appear here.");

  const handleSubmit = async (e) => {
    e.preventDefault(); 
    if (!question) return;

    setAnswer("Sozuki is thinking...");

    try {
      
      const response = await fetch("http://localhost:8000/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question: question })
      });

      const data = await response.json();
      setAnswer(data.answer); 

    } catch (error) {
      console.error("Error connecting to backend:", error);
      setAnswer("Error: Make sure your Python backend is running!");
    }
  };

  return (
    
    <form onSubmit={handleSubmit}>
      <div>ask sozuki</div>
      <input 
        type="text" 
        placeholder="Ask..." 
        value={question} 
        onChange={(e) => setQuestion(e.target.value)} 
      />
      <button type="submit">Send</button>
      
      <div style={{ marginTop: "20px", whiteSpace: "pre-wrap" }}>
        {answer}
      </div>
    </form>
  );
}

export default App;