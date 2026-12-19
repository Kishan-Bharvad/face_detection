from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import base64
import io
from PIL import Image, ImageDraw
from query import queryclass
import cv2
import time 
import os
import numpy as np
from query import queryclass 
import pickle
import face_recognition
import json


from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import base64
import io
from PIL import Image, ImageDraw
import json

# @csrf_exempt
# def index(request):
#     return render(request, 'index.html')

# from django.http import HttpResponse


# @csrf_exempt
# def process_frame(request):
#     if request.method == 'POST':
#         data = json.loads(request.body)
#         frame_data = data.get('frame', None)
#         frame_bytes = base64.b64decode(frame_data.split(',')[1])
#         print("\n\n\n\n",frame_data)
        
#         img1 = Image.open(io.BytesIO(frame_bytes))
#         print("\n\n\n\n",img1)
#         img=np.array(img1)
#         last_entry_times = {}
#         emp_id_count = {}
#         file = open('C:/Users/Kishan/Desktop/how_to_depleye_code/newEncodeFile12.p', 'rb')
#         encodewithID = pickle.load(file)
#         file.close()
#         encodelistknown, empID = encodewithID
#         print("\n******************************************************")
#         while True:
#             cfaceframe = face_recognition.face_locations(img)
#             encodecframe = face_recognition.face_encodings(img, cfaceframe)

#             for encodeface, faceloc in zip(encodecframe, cfaceframe):
#                 matches = face_recognition.compare_faces(encodelistknown, encodeface)
#                 facedis = face_recognition.face_distance(encodelistknown, encodeface)

#                 if min(facedis) <= 0.4:
#                     matchIndex = np.argmin(facedis)
#                     print(empID[matchIndex])
#                     empID1 = empID[matchIndex].split('_')[0]
#                     print(empID1)
#                     name = empID[matchIndex].split('_')[1]
#                     print(name)
#                     emp_id = int(empID1)

#                     last_entry_time = last_entry_times.get(emp_id, 0)
#                     ctime = time.strftime('%H:%M:%S')
#                     tdate = time.strftime('%Y/%m/%d')
#                     current_time = time.time()

#                     if current_time - last_entry_time >= 180:
            
#                         last_entry_times[emp_id] = current_time

                    
#                         emp_id_count[emp_id] = emp_id_count.get(emp_id, 0) + 1
#                         print(emp_id_count)
#                         print(last_entry_times)

#                         if emp_id_count[emp_id] % 2 == 0:
#                             a = queryclass()
#                             Type = 'out'
#                             b = a.insert_emp_attandace(emp_id, tdate, ctime, Type)
#                             # c = gritting(name)
#                             # print(c)
#                             print(pyttsx3.speak('good bye {}'.format(name)))
#                         else:
#                             a = queryclass()
#                             Type = 'in'
#                             b = a.insert_emp_attandace(emp_id, tdate, ctime, Type)
#                             c = gritting(name)
#                             print(c)  
# #               
#         # return HttpResponse({'processed_frame': processed_frame_data})
    
#         # print('\nsucess',a)
#     else:
#         print("no frames")




# import json
# import base64
# import io
# from PIL import Image
# from django.shortcuts import render
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from query import queryclass  # Import your queryclass here
# import face_recognition
# import pickle
# import time
# import pyttsx3
# def gritting(name=""):
#     a = time.strftime('%H')
#     b = int(a)
#     if 9<=b<12:
#         return pyttsx3.speak('good morning {}'.format(name))
#     elif 12<=b<16:
#         return pyttsx3.speak('good afternoon {}'.format(name))
#     elif 16<=b<19:
#         return pyttsx3.speak('good evening {}'.format(name))
#     else:
#         return pyttsx3.speak('good night {}'.format(name))

from gtts import gTTS
import os
import pygame


def pyg():
    pygame.init()
    pygame.mixer.init()
    mp3_file_path = "C:/face_detecgted_11111111/how_to_depleye_code/output.mp3"  # Replace with the actual path
    pygame.mixer.music.load(mp3_file_path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.quit()
    pygame.quit()

def gritting(name="",Type=""):
    if Type=="in":
        a = time.strftime('%H')
        b = int(a)
        if 9<=b<12:        
            text = 'Hello,good morning {}'.format(name)
            tts = gTTS(text)
            tts.save("output.mp3")
            # os.system("start output.mp3")
            a =pyg()
            
        elif 12<=b<16:        
            text = 'Hello,good afternoon {}'.format(name)
            tts = gTTS(text)
            tts.save("output.mp3")
            # os.system("start output.mp3")
            a =pyg()
            
        elif 16<=b<19:        
            text = 'Hello,good evening {}'.format(name)
            tts = gTTS(text)
            tts.save("output.mp3")
            # os.system("start output.mp3")
            a =pyg()
            
        else:
            text = 'Hello,good night {}'.format(name)
            tts = gTTS(text)
            tts.save("output.mp3")
            # os.system("start output.mp3")
            a =pyg()
            
    else:
        text = 'good bye  {}'.format(name)
        tts = gTTS(text)
        tts.save("output.mp3")
        # os.system("start output.mp3")
        a =pyg()


def index(request):
    return render(request, 'index.html')

def load_employee_data():
    with open('C:/face_detecgted_11111111/how_to_depleye_code/newEncodeFile12.p', 'rb') as file:
        encodewithID = pickle.load(file)
    encodelistknown, empID = encodewithID
    return encodelistknown, empID

def face_recognition_logic(encodelistknown,encodeface,empID):
    matches = face_recognition.compare_faces(encodelistknown, encodeface)
    facedis = face_recognition.face_distance(encodelistknown, encodeface)

    if min(facedis) <= 0.4:
        matchIndex = np.argmin(facedis)
        print(empID[matchIndex])
        empID1 = empID[matchIndex].split('_')[0]
        name = empID[matchIndex].split('_')[1]
        emp_id = int(empID1)
        return emp_id,name

def attandance_logic(emp_id,name,last_entry_times,emp_id_count,ctime,tdate,current_time):
    last_entry_time = last_entry_times.get(emp_id, 0)
    if current_time - last_entry_time >= 180:

        last_entry_times[emp_id] = current_time

    
        emp_id_count[emp_id] = emp_id_count.get(emp_id, 0) + 1
        print(emp_id_count)
        print(last_entry_times)

        if emp_id_count[emp_id] % 2 == 0:
            a = queryclass()
            Type = 'out'
            b = a.insert_emp_attandace(emp_id, tdate, ctime, Type)
            # b = a.insert_emp_attandace(emp_id, tdate, ctime, Type)
            c = gritting(name,Type)
            # return print(pyttsx3.speak('good bye {}'.format(name)))
        else:
            a = queryclass()
            Type = 'in'
            b = a.insert_emp_attandace(emp_id, tdate, ctime, Type)
            c = gritting(name,Type)
            return print(c)  

emp_id_count = {}
last_entry_times = {}
@csrf_exempt
def process_frame(request):
    try:
        
        ctime = time.strftime('%H:%M:%S')
        tdate = time.strftime('%Y/%m/%d')
        current_time = time.time()
        if request.method == 'POST':
            data = json.loads(request.body)
            frame_data = data.get('frame', None)
            frame_bytes = base64.b64decode(frame_data.split(',')[1])
            
            img1 = Image.open(io.BytesIO(frame_bytes))
            img = np.array(img1)
            
            # last_entry_time = last_entry_times.get(emp_id, 0)
            
           
            encodelistknown, empID = load_employee_data()  # Load this data outside the loop
            
            cfaceframe = face_recognition.face_locations(img)
            encodecframe = face_recognition.face_encodings(img, cfaceframe)
            
            for encodeface, faceloc in zip(encodecframe, cfaceframe):
                emp_id, name = face_recognition_logic(encodelistknown,encodeface,empID) # type: ignore
                result = attandance_logic(emp_id,name,last_entry_times,emp_id_count,ctime,tdate,current_time)
                return JsonResponse({'name': name, 'Type': result})
        else:
            pass
            # return HttpResponse('Frame processed unsuccessfully', status=400)
    except:
        print('\nsomething is wrong')

def final(request):
    if request.method == 'POST' :
        
        data = process_frame(request)
        name=data.get('name','')
        print(name)
        return render(request, 'index.html',{"recognizedName":name})
    
    return render(request,'index.html')