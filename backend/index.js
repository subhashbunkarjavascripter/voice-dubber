const express = require('express');
const cors = require('cors');
const multer = require('multer');
const axios = require('axios');
const FormData = require('form-data');
const fs = require("fs");
const path = require("path");

const app = express();
app.use(cors());
const upload = multer();

app.post('/dub', upload.single('audio'), async (req, res) => {
    try {
        const formData = new FormData();
        formData.append('file', req.file.buffer, { filename: 'audio.webm' });
        formData.append('target_lang', req.body.target_lang);

        // Forward to Python AI Service
        const response = await axios.post('http://localhost:8000/process', formData, {
            headers: { ...formData.getHeaders() }
        });

        res.json(response.data);
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: "Processing failed" });
    }
});


app.post("/upload", upload.single("audio"), async (req, res) => {
  try {
    console.log("FILE:", req.file);

    if (!req.file) {
      return res.status(400).send("No file received");
    }

    const file = req.file;

    const formData = new FormData();
    formData.append("file", file.buffer, file.originalname);

    const response = await axios.post(
      "http://localhost:8000/process-audio",
      formData,
      {
        headers: formData.getHeaders(),
        responseType: "arraybuffer",
      }
    );

    res.set({
      "Content-Type": "audio/wav",
    });

    res.send(response.data);
  } catch (err) {
    console.error(err);
    res.status(500).send("Error processing audio");
  }
});


app.listen(5001, () => console.log('Backend running on port 5001'));