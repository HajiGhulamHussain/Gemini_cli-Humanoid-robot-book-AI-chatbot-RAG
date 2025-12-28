import React, { useState, useRef } from "react";
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import Heading from '@theme/Heading';
import styles from './index.module.css';
import axios from "axios";

// Homepage Header
function HomepageHeader() {
  return (
    <header className={clsx("hero hero--primary", styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">Humanoid Robot AI ChatBot</Heading>
        <p className="hero__subtitle">Ask anything to your Humanoid AI!</p>
        <div className={styles.buttons}>
          <Link className="button button--secondary button--lg" to="/docs/physical-ai-intro">
            Docusaurus Tutorial - 5min ⏱️
          </Link>
        </div>
      </div>
    </header>
  );
}

// Floating Chat Button
function FloatingChatButton() {
  const { siteConfig } = useDocusaurusContext();
  const [open, setOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [lang, setLang] = useState("en");

  // Draggable
  const [pos, setPos] = useState({ right: 20, bottom: 20 });
  const dragRef = useRef(null);
  const isDragging = useRef(false);
  const offset = useRef({ x: 0, y: 0 });

  const startDrag = (e) => {
    isDragging.current = true;
    const rect = dragRef.current.getBoundingClientRect();
    offset.current = {
      x: e.clientX - rect.right,
      y: e.clientY - rect.bottom,
    };
    document.addEventListener("mousemove", drag);
    document.addEventListener("mouseup", stopDrag);
  };

  const drag = (e) => {
    if (!isDragging.current) return;
    const newRight = window.innerWidth - e.clientX - offset.current.x;
    const newBottom = window.innerHeight - e.clientY - offset.current.y;
    setPos({ right: Math.max(0, newRight), bottom: Math.max(0, newBottom) });
  };

  const stopDrag = () => {
    isDragging.current = false;
    document.removeEventListener("mousemove", drag);
    document.removeEventListener("mouseup", stopDrag);
  };

  const sendMessage = async () => {
    if (!input) return;
    const userMsg = { sender: "user", text: input };
    setMessages([...messages, userMsg]);
    setInput("");

    try {
      const res = await axios.post("http://127.0.0.1:8000/api/v1/chat", {
        message: input,
        lang,
      });
      const aiMsg = { sender: "ai", text: res.data.response };
      setMessages((prev) => [...prev, aiMsg]);
    } catch (err) {
      const errMsg = { sender: "ai", text: "Error contacting AI." };
      setMessages((prev) => [...prev, errMsg]);
    }
  };

  const placeholderText = lang === "en" ? "Ask Humanoid Robot..." : "Humanoid Robot se puchain...";

  return (
    <>
      {/* Floating Button */}
      <div
        ref={dragRef}
        onClick={() => setOpen(!open)}
        onMouseDown={startDrag}
        style={{
          position: "fixed",
          right: pos.right,
          bottom: pos.bottom,
          zIndex: 999999,
          background: "#2E7D32",
          color: "white",
          padding: "18px",
          borderRadius: "50%",
          fontSize: "28px",
          cursor: "grab",
          boxShadow: "0 4px 12px rgba(0,0,0,0.3)",
          transition: "transform 0.2s, box-shadow 0.2s",
        }}
        onMouseEnter={(e) => {
          e.currentTarget.style.transform = "scale(1.2)";
          e.currentTarget.style.boxShadow = "0 6px 18px rgba(0,0,0,0.4)";
        }}
        onMouseLeave={(e) => {
          if (!isDragging.current) {
            e.currentTarget.style.transform = "scale(1)";
            e.currentTarget.style.boxShadow = "0 4px 12px rgba(0,0,0,0.3)";
          }
        }}
      >
        🤖
      </div>

      {/* Chat Window */}
      {open && (
        <div
          style={{
            position: "fixed",
            right: pos.right,
            bottom: pos.bottom + 60,
            width: "350px",
            height: "450px",
            background: "white",
            border: "2px solid #2E7D32",
            borderRadius: "12px",
            zIndex: 999999,
            display: "flex",
            flexDirection: "column",
            boxShadow: "0 8px 20px rgba(0,0,0,0.3)",
          }}
        >
          {/* Top bar: Title + EN/UR */}
          <div
            style={{
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
              background: "#2E7D32",
              color: "white",
              padding: "8px 12px",
              borderTopLeftRadius: "10px",
              borderTopRightRadius: "10px",
              fontWeight: "bold",
            }}
          >
            <span>Humanoid Robot AI ChatBot</span>
            <div>
              <label style={{ marginRight: "6px", cursor: "pointer" }}>
                <input type="radio" name="lang" value="en" checked={lang === "en"} onChange={() => setLang("en")} /> EN
              </label>
              <label style={{ cursor: "pointer" }}>
                <input type="radio" name="lang" value="ur" checked={lang === "ur"} onChange={() => setLang("ur")} /> UR
              </label>
            </div>
          </div>

          {/* Messages */}
          <div style={{ flex: 1, overflowY: "auto", padding: "8px" }}>
            {messages.map((m, i) => (
              <div key={i} style={{ textAlign: m.sender === "user" ? "right" : "left", margin: "4px 0" }}>
                <span
                  style={{
                    background: m.sender === "user" ? "#2E7D32" : "#eee",
                    color: m.sender === "user" ? "white" : "black",
                    padding: "4px 8px",
                    borderRadius: "8px",
                    display: "inline-block",
                  }}
                >
                  {m.text}
                </span>
              </div>
            ))}
          </div>

          {/* Input + Ask */}
          <div style={{ display: "flex", gap: "5px", padding: "8px" }}>
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder={placeholderText}
              style={{ flex: 1, padding: "8px", borderRadius: "8px", border: "1px solid #ccc", outline: "none" }}
              onKeyDown={(e) => e.key === "Enter" && sendMessage()}
            />
            <button
              onClick={sendMessage}
              style={{ padding: "8px 12px", background: "#2E7D32", color: "white", border: "none", borderRadius: "8px", cursor: "pointer" }}
              onMouseEnter={(e) => (e.currentTarget.style.background = "#1B5E20")}
              onMouseLeave={(e) => (e.currentTarget.style.background = "#2E7D32")}
            >
              Ask
            </button>
          </div>
        </div>
      )}
    </>
  );
}

// ✅ Default export Home component
export default function Home() {
  return (
    <Layout title="Humanoid Robot AI ChatBot">
      <HomepageHeader />
      <main>
        <HomepageFeatures />
      </main>
      <FloatingChatButton />
    </Layout>
  );
}
