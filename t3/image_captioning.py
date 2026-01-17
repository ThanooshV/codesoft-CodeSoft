from PIL import Image
from torchvision import transforms
import torch
from torchvision.models import resnet50
from transformers import BlipProcessor, BlipForConditionalGeneration
import matplotlib.pyplot as plt

def load_image(image_path):
    image = Image.open(image_path).convert("RGB")
    preprocess = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                             std=[0.229, 0.224, 0.225])
    ])
    image_tensor = preprocess(image).unsqueeze(0)
    return image, image_tensor

def extract_features(image_tensor):
    resnet = resnet50(pretrained=True)
    resnet.eval()
    modules = list(resnet.children())[:-1]  
    resnet_feature_extractor = torch.nn.Sequential(*modules)
    with torch.no_grad():
        features = resnet_feature_extractor(image_tensor)
        features = features.view(features.size(0), -1)  
    return features

def generate_caption(image_path):
    raw_image, image_tensor = load_image(image_path)

    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

    inputs = processor(raw_image, return_tensors="pt")
    out = model.generate(**inputs)
    caption = processor.decode(out[0], skip_special_tokens=True)

    plt.imshow(raw_image)
    plt.axis("off")
    plt.title(caption)
    plt.show()

    return caption

if __name__ == "__main__":
    image_path = "v.jpg"  
    caption = generate_caption(image_path)
    print("Generated Caption:", caption)
