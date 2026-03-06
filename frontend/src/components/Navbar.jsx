// import { useNavigate } from "react-router-dom";

// export default function Navbar() {
//   const navigate = useNavigate();

//   const handleLogout = () => {
//     localStorage.removeItem("access_token");
//     navigate("/");
//   };

//   return (
//     <div style={styles.nav}>
//       <div style={styles.logo}>📘 DocAI</div>

//       <button style={styles.logout} onClick={handleLogout}>
//         Logout
//       </button>
//     </div>
//   );
// }

// const styles = {
//   nav: {
//     height: "70px",
//     padding: "0 40px",
//     background: "#1e293b",
//     display: "flex",
//     justifyContent: "space-between",
//     alignItems: "center",
//     color: "white",
//     boxShadow: "0 4px 12px rgba(0,0,0,0.1)",
//   },
//   logo: {
//     fontSize: "20px",
//     fontWeight: "600",
//   },
//   logout: {
//     background: "#ef4444",
//     border: "none",
//     padding: "8px 18px",
//     borderRadius: "8px",
//     color: "white",
//     cursor: "pointer",
//     fontWeight: "500",
//   },
// };

import { useNavigate } from "react-router-dom";

export default function Navbar() {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    navigate("/");
  };

  return (
    <div style={styles.nav}>
      <div style={styles.logo}>📘 DocAI</div>

      <button style={styles.logout} onClick={handleLogout}>
        Logout
      </button>
    </div>
  );
}

const styles = {
  nav: {
    height: "70px",
    padding: "0 40px",
    background: "#1e293b",
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    color: "white",
  },

  logo: {
    fontSize: "22px",
    fontWeight: "700",
  },

  logout: {
    background: "#ef4444",
    border: "none",
    padding: "8px 18px",
    borderRadius: "8px",
    color: "white",
    cursor: "pointer",
    fontWeight: "600",
    width: "auto",
  },
};
