import requests
from PIL import ImageEnhance,ImageFilter
from io import BytesIO
hf_api_key = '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'

def generate(prompt):
    api_url ="https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers = {'Authorization':f"Bearer{hf_api_key}"}
    payload = {'inputs':prompt}

    response = requests.post(api_url,headers=headers,json=payload)
    if response.status_code == 200:
        image = Image.open(Bytes.IO(response.content))
        return image
    else:
        raise Exception(f"Request falied {response.status_code}") 

def post_process(image):
    enhancer = ImageEnhance.Brightness(image)
    bright_img = enhancer.enhance(1.2)
    enhancer = ImageEnhance.Contrast(bright_img)
    contrast_img = enhancer.enhance(1.3)
    soft_focus_img = contrast_img.filter(ImageFilter.GaussianBlur(radius=2))
    return soft_foucus_img

def main():
    print('Welcome to the Post-Processing Wizard')
    print('This programme generates image from text and applies post processing effects') 
    print('Type exit to quit')

    while True:
        user_inp = input('Enter your prompt(or exit to quit):')
        if user_inp.lower()=='exit':
            print('Good bye')
            break
        try:
            print('Generating Image..')
            image = generate(user_inp)
            print('Applying effects')
            proc_img = post_process(image)
            proc_img.show()

            save_opt = input('Do you want to save the file ?(yes/no)').strip().lower()
            if save_opt == 'yes':
                file_name = input('Enter the name for the file without extension:').strip()
                proc_img.save(f"{file_name}.png")
                print(f'File saved as {file_name}.png')
            print("-"*80 + "\n")
        except Exception as e:
            print("An error occured",e)
                    
if __name__=="__main__":
    main()

