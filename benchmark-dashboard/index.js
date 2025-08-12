const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const PORT = 3000;
const BENCHMARK_DIR = path.join(__dirname, "benchmark");

// ... after your app initialization
app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "views"));

function loadBenchmarkFiles() {
  try {
    const files = fs.readdirSync(BENCHMARK_DIR);
    return files.filter(f => f.endsWith(".json") && f.startsWith("all_benchmarks_"));
  } catch {
    return [];
  }
}

function loadBenchmarkData(filename) {
  try {
    const data = fs.readFileSync(path.join(BENCHMARK_DIR, filename), "utf8");
    return JSON.parse(data);
  } catch {
    return null;
  }
}

app.get("/", (req, res) => {
  const files = loadBenchmarkFiles();

  // If ?file=filename query param is given, load data for that file
  const selectedFile = req.query.file;
  let benchmarkData = null;

  if (selectedFile && files.includes(selectedFile)) {
    benchmarkData = loadBenchmarkData(selectedFile);
  }

  res.render("index", { files, selectedFile, benchmarkData });
});

app.listen(PORT, () => {
  console.log(`Server running at http://localhost:${PORT}`);
});
