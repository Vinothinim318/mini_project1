import React from "react";
import { useNavigate } from "react-router-dom";
import "./Dashboard.css";

function Dashboard() {
  const navigate = useNavigate();
return (
  <div className="dashboard-container">
    <h2>Dashboard</h2>

    <button onClick={() => navigate("/encrypt")}>
      Go to Encrypt Page
    </button><br/><br/>

    <button onClick={() => navigate("/decrypt")}>
      Go to Decrypt Page
    </button><br/><br/>

    <button
      onClick={() => {
        localStorage.removeItem("username");
        navigate("/");
      }}
    >
      Logout
    </button>
  </div>
);

}

export default Dashboard;  