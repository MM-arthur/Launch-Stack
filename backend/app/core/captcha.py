import random
import string
import base64
from io import BytesIO
from typing import Dict
import uuid

try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


class CaptchaService:
    def __init__(self):
        self.captchas: Dict[str, str] = {}

    def generate(self, width: int = 120, height: int = 40, length: int = 4) -> dict:
        captcha_id = str(uuid.uuid4())
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
        
        self.captchas[captcha_id] = code.lower()
        
        if PIL_AVAILABLE:
            img_base64 = self._generate_image(code, width, height)
        else:
            img_base64 = self._generate_simple_code(code)
        
        return {
            "code": 200,
            "message": "成功",
            "captchaEnabled": True,
            "data": {
                "img": img_base64,
                "uuid": captcha_id
            }
        }

    def _generate_image(self, code: str, width: int, height: int) -> str:
        img = Image.new('RGB', (width, height), color=(255, 255, 255))
        draw = ImageDraw.Draw(img)
        
        try:
            font = ImageFont.load_default(size=28)
        except TypeError:
            font = ImageFont.load_default()
        
        for i, char in enumerate(code):
            x = 20 + i * 25
            y = random.randint(5, 10)
            color = (random.randint(0, 100), random.randint(0, 100), random.randint(0, 100))
            draw.text((x, y), char, font=font, fill=color)
        
        for _ in range(100):
            x = random.randint(0, width)
            y = random.randint(0, height)
            draw.point((x, y), fill=(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
        
        for _ in range(3):
            x1 = random.randint(0, width)
            y1 = random.randint(0, height)
            x2 = random.randint(0, width)
            y2 = random.randint(0, height)
            draw.line((x1, y1, x2, y2), fill=(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
        
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        img_base64 = base64.b64encode(buffer.getvalue()).decode()
        
        return f"data:image/png;base64,{img_base64}"

    def _generate_simple_code(self, code: str) -> str:
        return f"data:text/plain;base64,{base64.b64encode(code.encode()).decode()}"

    def verify(self, captcha_id: str, code: str) -> bool:
        if captcha_id not in self.captchas:
            return False
        
        stored_code = self.captchas.pop(captcha_id)
        return stored_code == code.lower()


captcha_service = CaptchaService()
