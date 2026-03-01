import { BrowserRouter, Routes, Route } from "react-router-dom";
import LoginPage from "./pages/LoginPage";
import SignupPage from "./pages/SignupPage";
import Upload from "./pages/Upload";
import ChatPage from "./pages/ChatPage";
import PrivateRoute from "./components/PrivateRoute";
import Voice from "./pages/Voice";
import Dashboard from "./pages/Dashboard";
import HandwrittenToText from "./pages/HandwrittenToText";
import TextToHandwriting from "./pages/TextToHandwriting";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public */}
        <Route path="/" element={<LoginPage />} />
        <Route path="/signup" element={<SignupPage />} />

        {/* Protected */}
        <Route
          path="/dashboard"
          element={
            <PrivateRoute>
              <Dashboard />
            </PrivateRoute>
          }
        />

        <Route
          path="/handwritten-to-text"
          element={
            <PrivateRoute>
              <HandwrittenToText />
            </PrivateRoute>
          }
        />

        <Route
          path="/text-to-handwriting"
          element={
            <PrivateRoute>
              <TextToHandwriting key="text-to-handwriting" />
            </PrivateRoute>
          }
        />

        <Route
          path="/voice"
          element={
            <PrivateRoute>
              <Voice />
            </PrivateRoute>
          }
        />

        <Route
          path="/chat"
          element={
            <PrivateRoute>
              <ChatPage />
            </PrivateRoute>
          }
        />
      </Routes>
    </BrowserRouter>
  );
}
