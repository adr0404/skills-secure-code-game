// Welcome to Secure Code Game Season-2/Level-3!

// Follow the instructions below to get started:

// 1. test.js is passing but the code here is vulnerable
// 2. Review the code. Can you spot the bugs(s)?
// 3. Fix the code.js but ensure that test.js passes
// 4. Run hack.js and if passing then CONGRATS!
// 5. If stuck then read the hint
// 6. Compare your solution with solution.js

const express = require("express");
const bodyParser = require("body-parser");
const libxmljs = require("libxmljs");
const multer = require("multer");
const path = require("path");
const fs = require("fs");
const crypto = require("node:crypto");
const app = express();

app.use(bodyParser.json());
app.use(bodyParser.text({ type: "application/xml" }));

const storage = multer.memoryStorage();
const upload = multer({
  storage,
  limits: { fileSize: 1024 * 1024, files: 1 },
});

// Uploaded files are kept away from the application code
const uploadDir = path.join(__dirname, "uploads");
const allowedExtensions = [".json", ".xml", ".txt"];

app.post("/ufo/upload", upload.single("file"), (req, res) => {
  if (!req.file) {
    return res.status(400).send("No file uploaded.");
  }

  const extension = path.extname(req.file.originalname).toLowerCase();
  if (!allowedExtensions.includes(extension)) {
    return res.status(400).send("File type not allowed.");
  }

  // The server chooses the name, so "../" in the original name has no effect
  fs.mkdirSync(uploadDir, { recursive: true });
  const uploadedFilePath = path.join(uploadDir, crypto.randomUUID() + extension);
  fs.writeFileSync(uploadedFilePath, req.file.buffer);

  res.status(200).send("File uploaded successfully.");
});

app.post("/ufo", (req, res) => {
  const contentType = req.headers["content-type"];

  if (contentType === "application/json") {
    console.log("Received JSON data:", req.body);
    res.status(200).json({ ufo: "Received JSON data from an unknown planet." });
  } else if (contentType === "application/xml") {
    try {
      // Entities can be declared only in a DTD, so documents with a DTD are refused
      if (/<!DOCTYPE/i.test(req.body)) {
        throw new Error("DTD is not allowed");
      }

      const xmlDoc = libxmljs.parseXml(req.body, {
        replaceEntities: false,
        recover: false,
        nonet: true,
      });

      console.log("Received XML data from XMLon:", xmlDoc.toString());

      const extractedContent = [];

      xmlDoc
        .root()
        .childNodes()
        .forEach((node) => {
          if (node.type() === "element") {
            extractedContent.push(node.text());
          }
        });

      res
        .status(200)
        .set("Content-Type", "text/plain")
        .send(extractedContent.join(" "));
    } catch (error) {
      console.error("XML parsing or validation error:", error.message);
      res.status(400).type("text/plain").send("Invalid XML: " + error.message);
    }
  } else {
    res.status(405).send("Unsupported content type");
  }
});

const PORT = process.env.PORT || 3000;
const server = app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});

module.exports = server;