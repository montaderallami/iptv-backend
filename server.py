import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import subprocess

app = Flask(__name__)
CORS(app)

@app.route('/get_link', methods=['GET'])
def get_youtube_stream():
    video_id = request.args.get('id')
    if not video_id:
        return jsonify({"error": "No video ID provided"}), 400

    youtube_url = f"https://www.youtube.com/watch?v={video_id}"

    try:
        # استخدام كوكيز (اختياري) لتجنب الحظر، لكن سنجرب بدونه أولاً
        command = f"yt-dlp -g -f 95/96/94/best {youtube_url}"
        direct_url = subprocess.check_output(command, shell=True).decode('utf-8').strip()
        return jsonify({"stream_url": direct_url})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # نترك Gunicorn يتولى التشغيل، هذا السطر للاختبار المحلي فقط
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
