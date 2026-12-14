const express = require("express");
const { MongoClient } = require("mongodb");

const app = express();

const client = new MongoClient(
    process.env.MONGO_URL || "mongodb://mongo:27017"
);

app.get("/", async (req, res) => {
    try {
        await client.connect();

        const db = client.db("devopsdb");
        const collection = db.collection("visits");

        await collection.insertOne({
            time: new Date()
        });

        const count = await collection.countDocuments();

        res.send(`
            <html>
            <body style="font-family:Arial;text-align:center;
            background:#e8f5e9;padding:60px;">
                <h1>Welcome to DevOps Node.js Application</h1>
                <h2>MongoDB Connected Successfully</h2>
                <p>Total Visits: ${count}</p>
                <p>Deployed using Docker Compose</p>
            </body>
            </html>
        `);
    } catch (error) {
        res.status(500).send("Database connection failed");
    }
});

app.listen(3000, "0.0.0.0", () => {
    console.log("Application running on port 3000");
});
