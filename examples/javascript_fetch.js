/**
 * Aira Sovereign AI Gateway - Node.js / Browser Native Fetch Example
 */

async function queryAira() {
  const response = await fetch("https://airaai-8ibs.onrender.com/v1/chat/completions", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model: "aira-3-ultra",
      messages: [{ role: "user", content: "Explain quantum superposition in 2 sentences." }]
    })
  });

  const data = await response.json();
  console.log("\nAira Response:\n", data.choices[0].message.content);
}

queryAira().catch(console.error);
