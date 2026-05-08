import cloudinary
import cloudinary.uploader
from core.config import settings

# Configure Cloudinary
cloudinary.config(
    cloud_name=settings.CLOUDINARY_CLOUD_NAME,
    api_key=settings.CLOUDINARY_API_KEY,
    api_secret=settings.CLOUDINARY_API_SECRET,
    secure=True
)

async def upload_image(file) -> str:
    """
    Uploads an image file to Cloudinary and returns the secure URL.
    """
    contents = await file.read()
    result = cloudinary.uploader.upload(
        contents,
        folder="civic_issues",
        resource_type="image"
    )
    return result["secure_url"]
