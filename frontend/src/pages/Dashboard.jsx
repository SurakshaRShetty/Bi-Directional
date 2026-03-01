import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const navigate = useNavigate();

  return (
    <div style={styles.container}>
      <h1>📚 Document Processing System</h1>

      <div style={styles.grid}>
        <button
          style={styles.card}
          onClick={() => navigate("/handwritten-to-text")}
        >
          ✍ Handwritten → Text
        </button>

        <button
          style={styles.card}
          onClick={() => navigate("/text-to-handwriting")}
        >
          📝 Text → Handwritten
        </button>

        <button style={styles.card} onClick={() => navigate("/voice")}>
          🎤 Voice → Text / Handwriting
        </button>

        <button style={styles.card} onClick={() => navigate("/chat")}>
          🤖 RAG Chat System
        </button>
      </div>
    </div>
  );
}

const styles = {
  container: {
    padding: "40px",
    textAlign: "center",
  },
  grid: {
    marginTop: "40px",
    display: "grid",
    gridTemplateColumns: "repeat(2, 1fr)",
    gap: "20px",
  },
  card: {
    padding: "30px",
    fontSize: "18px",
    cursor: "pointer",
    borderRadius: "10px",
    border: "1px solid #ddd",
    background: "#f4f6f9",
  },
};
