import React, { useState } from "react";

export default function ChatBot() {
  const [open, setOpen] = useState(false);

  return (
    <>
      <div
        onClick={() => setOpen(!open)}
        style={{
          position: "fixed",
          right: "20px",
          bottom: "20px",
          fontSize: "40px",
          cursor: "pointer",
          zIndex: 999999,
          background: "yellow"
        }}
      >
        🤖
      </div>

      {open && (
        <div
          style={{
            position: "fixed",
            right: "20px",
            bottom: "80px",
            width: "300px",
            height: "200px",
            background: "white",
            border: "2px solid black",
            zIndex: 999999,
            padding: "10px"
          }}
        >
          CHAT OPEN
        </div>
      )}
    </>
  );
}
