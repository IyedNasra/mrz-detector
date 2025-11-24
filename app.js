const express = require('express');
const multer = require('multer');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const logStream = fs.createWriteStream(path.join(__dirname, 'server.log'), { flags: 'a' });
console.log = function (d) {
    logStream.write(new Date().toISOString() + ' ' + d + '\n');
    process.stdout.write(new Date().toISOString() + ' ' + d + '\n');
};
console.error = console.log;

const app = express();
const upload = multer({ dest: 'img/' });

app.post('/upload', upload.single('image'), (req, res) => {
    if (!req.file) {
        return res.status(400).json({ error: 'No file uploaded.' });
    }

    const imagePath = req.file.path;
    const pythonProcess = spawn('python3', ['imagetomrz.py', imagePath]);

    let dataToSend = '';
    let errorData = '';

    pythonProcess.stdout.on('data', (data) => {
        dataToSend += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
        errorData += data.toString();
    });

    pythonProcess.on('close', (code) => {
        fs.unlink(imagePath, (err) => {
            if (err) console.error("Error deleting file:", err);
        });

        if (code !== 0) {
            console.error(`Python script exited with code ${code}`);
            console.error(`stderr: ${errorData}`);
            return res.status(500).json({ error: 'Error processing image.', details: errorData });
        }

        try {
            const jsonData = JSON.parse(dataToSend);
            if (jsonData.error) {
                return res.status(400).json(jsonData);
            }
            res.json(jsonData);
        } catch (error) {
            console.error('Failed to parse JSON from Python script:', error);
            res.status(500).json({ error: 'Failed to parse MRZ data.', details: dataToSend });
        }
    });
});

const PORT = process.env.PORT || 3000;
const server = app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});

process.on('SIGTERM', () => {
    server.close(() => {
        console.log('Process terminated')
    })
})
