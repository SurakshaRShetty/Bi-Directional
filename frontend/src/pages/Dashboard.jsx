import { useNavigate } from "react-router-dom";
import { useEffect } from "react";
import Navbar from "../components/Navbar";

export default function Dashboard() {
  const navigate = useNavigate();

  useEffect(() => {
    const token = localStorage.getItem("access_token");
    if (!token) navigate("/");
  }, [navigate]);

  return (
    <>
      <Navbar />

      <div style={styles.wrapper}>
        <div style={styles.content}>
          <h1 style={styles.title}>Document Processing System</h1>
          <p style={styles.subtitle}>AI-powered smart document tools</p>

          <div style={styles.grid}>
            <Card
              icon="✍️"
              title="Handwritten → Text"
              desc="Convert handwritten images into digital text"
              onClick={() => navigate("/handwritten-to-text")}
            />

            <Card
              icon="📝"
              title="Text → Handwriting"
              desc="Generate realistic handwritten PDFs"
              onClick={() => navigate("/text-to-handwriting")}
            />

            <Card
              icon="🎤"
              title="Voice Processing"
              desc="Convert speech into text or handwriting"
              onClick={() => navigate("/voice")}
            />

            <Card
              icon="🤖"
              title="RAG Chat System"
              desc="Chat with your uploaded documents"
              onClick={() => navigate("/chat")}
            />
          </div>
        </div>
      </div>
    </>
  );
}

function Card({ icon, title, desc, onClick }) {
  return (
    <div style={styles.card} onClick={onClick}>
      <div style={styles.icon}>{icon}</div>
      <h3>{title}</h3>
      <p style={styles.desc}>{desc}</p>
    </div>
  );
}

const styles = {
  wrapper: {
    height: "calc(100vh - 70px)",
    background: "linear-gradient(135deg, #eef2ff, #f8fafc)",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
  },
  content: {
    width: "100%",
    maxWidth: "1100px",
    textAlign: "center",
  },
  title: {
    fontSize: "34px",
    fontWeight: "700",
    marginBottom: "10px",
    color: "#1e293b",
  },
  subtitle: {
    color: "#64748b",
    marginBottom: "40px",
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(250px, 1fr))",
    gap: "25px",
  },
  card: {
    background: "rgba(255,255,255,0.7)",
    backdropFilter: "blur(10px)",
    padding: "30px",
    borderRadius: "20px",
    cursor: "pointer",
    boxShadow: "0 8px 20px rgba(0,0,0,0.08)",
    transition: "all 0.3s ease",
  },
  icon: {
    fontSize: "42px",
    marginBottom: "15px",
  },
  desc: {
    fontSize: "14px",
    color: "#64748b",
  },
};
