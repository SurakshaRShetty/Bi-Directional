// import { useState } from "react";
// import api from "../api/axios";
// import Header from "../components/Header";

// export default function ChatPage() {
//   const [question, setQuestion] = useState("");
//   const [answer, setAnswer] = useState("");
//   const [error, setError] = useState("");

//   const ask = async () => {
//     const documentId = localStorage.getItem("document_id");

//     if (!documentId) {
//       setError("Please upload a document first");
//       return;
//     }

//     try {
//       const res = await api.post("/chat/ask", {
//         document_id: Number(documentId),
//         question,
//       });

//       setAnswer(res.data.answer);
//       setError("");
//     } catch {
//       setError("Failed to get answer");
//     }
//   };

//   return (
//     <>
//       <Header />

//       <div style={styles.page}>
//         <div style={styles.card}>
//           <h2>Chat with your Document</h2>

//           <textarea
//             style={styles.textarea}
//             placeholder="Ask a question..."
//             value={question}
//             onChange={(e) => setQuestion(e.target.value)}
//           />

//           <button style={styles.button} onClick={ask}>
//             Ask
//           </button>

//           {error && <p style={styles.error}>{error}</p>}

//           {answer && (
//             <div style={styles.answerBox}>
//               <b>Answer:</b>
//               <p>{answer}</p>
//             </div>
//           )}
//         </div>
//       </div>
//     </>
//   );
// }

// const styles = {
//   page: {
//     background: "#f5f7fb",
//     minHeight: "100vh",
//     display: "flex",
//     justifyContent: "center",
//     paddingTop: "40px",
//   },
//   card: {
//     background: "#fff",
//     width: "700px",
//     padding: "30px",
//     borderRadius: "10px",
//     boxShadow: "0 10px 25px rgba(0,0,0,0.1)",
//   },
//   textarea: {
//     width: "100%",
//     height: "120px",
//     padding: "12px",
//     borderRadius: "6px",
//     border: "1px solid #ccc",
//     marginBottom: "12px",
//   },
//   button: {
//     background: "#2563eb",
//     color: "#fff",
//     border: "none",
//     padding: "10px 18px",
//     borderRadius: "6px",
//     cursor: "pointer",
//   },
//   error: {
//     color: "red",
//     marginTop: "10px",
//   },
//   answerBox: {
//     background: "#f1f5f9",
//     padding: "15px",
//     borderRadius: "6px",
//     marginTop: "20px",
//   },
// };
import { useState } from "react";

export default function ChatPage() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [uploaded, setUploaded] = useState(false);

  const token = localStorage.getItem("access_token");

  const handleUpload = async () => {
    if (!file) {
      alert("Select a file first");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch("http://127.0.0.1:8000/documents", {
      method: "POST",
      headers: {
        Authorization: "Bearer " + token,
      },
      body: formData,
    });

    if (!response.ok) {
      alert("Upload failed");
      return;
    }

    setUploaded(true);
    alert("File uploaded successfully");
  };

  const handleAsk = async () => {
    if (!question.trim()) {
      alert("Enter question");
      return;
    }

    const token = localStorage.getItem("access_token");

    const response = await fetch("http://127.0.0.1:8000/rag/answer", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: "Bearer " + token,
      },
      body: JSON.stringify({
        query: question,
        top_k: 7,
      }),
    });

    if (!response.ok) {
      alert("Failed to get answer");
      return;
    }

    const data = await response.json();
    setAnswer(data.answer);
  };

  return (
    <div style={{ padding: "40px" }}>
      <h2>📄 RAG Chatbot</h2>

      <h3>Upload Document</h3>
      <input
        type="file"
        accept=".pdf,.txt"
        onChange={(e) => setFile(e.target.files[0])}
      />
      <button onClick={handleUpload}>Upload</button>

      {uploaded && (
        <>
          <hr />
          <h3>Ask Question</h3>
          <textarea
            rows="4"
            cols="60"
            placeholder="Ask a question about your document..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />
          <br />
          <button onClick={handleAsk}>Ask</button>

          <h3>Answer:</h3>
          <p>{answer}</p>
        </>
      )}
    </div>
  );
}
