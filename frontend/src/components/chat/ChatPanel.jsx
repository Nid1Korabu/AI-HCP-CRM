import { useState } from "react";
import {
  Paper,
  Typography,
  TextField,
  Button,
  Box,
} from "@mui/material";
import axios from "axios";

const ChatPanel = ({ setInteractionData }) => {
  const [message, setMessage] = useState("");
  const [chatHistory, setChatHistory] = useState([]);

  const sendMessage = async () => {
    if (!message.trim()) return;

    const userMessage = message;

    // Add user's message
    setChatHistory((prev) => [
      ...prev,
      {
        sender: "user",
        text: userMessage,
      },
    ]);

    setMessage("");

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/interaction/log",
        {
          message: userMessage,
        }
      );

      let aiMessage = "";

      if (res.data.tool === "log") {
        const info = res.data.result;

        aiMessage = `✅ Interaction logged successfully!

Doctor: ${info.hcp_name}

Type: ${info.interaction_type}

Topic: ${info.topics_discussed}

Sentiment: ${info.sentiment}

Outcome: ${info.outcomes}

Follow Up: ${info.follow_up_actions}`;

        setInteractionData(info);
      } else if (typeof res.data.result === "object") {
        aiMessage = JSON.stringify(res.data.result, null, 2);
      } else {
        aiMessage = res.data.result;
      }

      setChatHistory((prev) => [
        ...prev,
        {
          sender: "ai",
          text: aiMessage,
        },
      ]);
    } catch (err) {
      console.error(err);

      setChatHistory((prev) => [
        ...prev,
        {
          sender: "ai",
          text: "❌ Something went wrong while contacting the server.",
        },
      ]);
    }
  };

  return (
    <Paper
      elevation={3}
      sx={{
        height: "100%",
        p: 3,
        borderRadius: 3,
        display: "flex",
        flexDirection: "column",
      }}
    >
      <Typography variant="h5" gutterBottom>
        AI Assistant
      </Typography>

      <TextField
        fullWidth
        multiline
        rows={4}
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="Type your interaction..."
      />

      <Button
        variant="contained"
        sx={{ mt: 2 }}
        onClick={sendMessage}
      >
        Send
      </Button>

      <Box
        sx={{
          mt: 3,
          flex: 1,
          overflowY: "auto",
          display: "flex",
          flexDirection: "column",
          gap: 2,
        }}
      >
        {chatHistory.map((chat, index) => (
          <Paper
            key={index}
            elevation={2}
            sx={{
              p: 2,
              borderRadius: 2,
              bgcolor:
                chat.sender === "user"
                  ? "#E3F2FD"
                  : "#F5F5F5",
              alignSelf:
                chat.sender === "user"
                  ? "flex-end"
                  : "flex-start",
              maxWidth: "90%",
              whiteSpace: "pre-wrap",
            }}
          >
            <Typography
              fontWeight="bold"
              gutterBottom
            >
              {chat.sender === "user"
                ? "👤 You"
                : "🤖 AI Assistant"}
            </Typography>

            <Typography>{chat.text}</Typography>
          </Paper>
        ))}
      </Box>
    </Paper>
  );
};

export default ChatPanel;