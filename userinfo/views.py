from django.contrib import messages

from django.shortcuts import redirect, render
from django.views import View
from django.http import HttpResponse, JsonResponse, HttpResponseForbidden
from django.template import loader
from django.utils.timezone import now
import pandas as pd
import json
import uuid 
from .models import Benhnhan, Phieukham, Bacsi, Dieuduong 
from supabase import create_client
from django.conf import settings    




SUPABASE_URL = "https://bjydnrzyperreqtdznvm.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImJqeWRucnp5cGVycmVxdGR6bnZtIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjIzMTU2NDIsImV4cCI6MjA3Nzg5MTY0Mn0.TEt_MnxSNOlZxDMhOD4vvjw90v7q-hjxhyCamSoMaG0"
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_authenticated_user_id(request):
    return request.session.get("auth_id", None)

def get_user_role_and_object(user_id):
    if not user_id:
        return "unknown", None, None

    bacsi_obj = Bacsi.objects.filter(auth_id=user_id).first()
    if bacsi_obj:
        return "bacsi", bacsi_obj, None

    dieuduong_obj = Dieuduong.objects.filter(auth_id=user_id).first()
    if dieuduong_obj:
        return "dieuduong", None, dieuduong_obj

    return "unknown", None, None


def dangky(request):
    if request.method == "POST":
        role = request.POST.get("role")  
        email = request.POST.get("email")
        password = request.POST.get("password")
        hoten = request.POST.get("hoten")
        gioitinh = request.POST.get("gioitinh")
        ngaysinh = request.POST.get("ngaysinh")
        sdt = request.POST.get("sdt")

        res = supabase.auth.sign_up({
            "email": email,
            "password": password
        })

        if res.user:
            auth_id = res.user.id  
          
            if role == "bacsi":
                Bacsi.objects.create(
                    mabs=str(uuid.uuid4()),  
                    auth_id=auth_id,
                    hoten=hoten,
                    gioitinh=gioitinh,
                    ngaysinh=ngaysinh,
                    sdt=sdt
                )
            elif role == "dieuduong":
                Dieuduong.objects.create(
                    madd=str(uuid.uuid4()),  
                    auth_id=auth_id,
                    hoten=hoten,
                    gioitinh=gioitinh,
                    ngaysinh=ngaysinh,
                    sdt=sdt
                )

          
            return redirect("dangnhap")
        else:
            messages.error(request, "Đăng ký thất bại. Email có thể đã tồn tại.")

    return render(request, "dangky.html")



def dangnhap(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        res = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        if res.user:
            auth_id = res.user.id

            request.session["auth_id"] = auth_id

           
            if Bacsi.objects.filter(auth_id=auth_id).exists():
                request.session["role"] = "bacsi"
                return redirect("bacsi_dashboard")
            elif Dieuduong.objects.filter(auth_id=auth_id).exists():
                request.session["role"] = "dieuduong"
                return redirect("dieuduong_dashboard")
            else:
                request.session["role"] = "unknown"
                
                return redirect("dangnhap")
        else:
            messages.error(request, "Email hoặc mật khẩu không đúng.")

    return render(request, "dangnhap.html")


def dangxuat(request):
    request.session.flush()
    messages.success(request, "Đăng xuất thành công.")
    return redirect("dangnhap")




def generate_ma_bn():
    last = Benhnhan.objects.order_by('-mabn').first()
    if not last:
        return "BN001"
  
    try:
        num = int(last.mabn.replace("BN", ""))
    except ValueError:
        
        return "BN001" 
        
    return f"BN{num+1:03d}"


def generate_ma_pk():
    last = Phieukham.objects.order_by('-mapk').first()
    if not last:
        return "PK001"
    try:
        num = int(last.mapk.replace("PK", ""))
    except ValueError:
        return "PK001"
        
    return f"PK{num+1:03d}"

def trangchu(request):
    template = loader.get_template('trangchu.html')
    return HttpResponse(template.render({}, request))

def dieuduong_dashboard(request):
    user_id = get_authenticated_user_id(request)
    role, bacsi_obj, dieuduong_obj = get_user_role_and_object(user_id)

    if role != "dieuduong":
        messages.error(request, "Bạn không có quyền truy cập trang này.")
        return redirect("dangnhap")

    file_path = "D:/---UIT---/hethongyte/baitap/hanhchinh_func.xlsx"
    data = {"tinh": [], "xa": []} 

    try:
        df_tinh = pd.read_excel(file_path, sheet_name=0, header=None)
        df_tinh.columns = ["STT", "MaTinh", "TenTinh"]
        
        df_xa = pd.read_excel(file_path, sheet_name=1, header=None)
        df_xa.columns = ["STT", "MaXa", "TenXa", "TenTinh"]
        
        # Làm sạch và ghép dữ liệu
        df_tinh["TenTinh"] = df_tinh["TenTinh"].str.strip().str.lower()
        df_xa["TenTinh"] = df_xa["TenTinh"].str.strip().str.lower()
        df_xa = df_xa.merge(df_tinh[["MaTinh", "TenTinh"]], on="TenTinh", how="left")
        
        data = {
            "tinh": df_tinh.to_dict(orient="records"),
            "xa": df_xa.to_dict(orient="records"),
        }
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy file hành chính tại đường dẫn: {file_path}")
    except Exception as e:
        print(f"Lỗi khi xử lý file Excel: {e}")
        
    hanhchinh_json = json.dumps(data, ensure_ascii=False)
    

    danh_sach_bac_si = Bacsi.objects.all()
   
    danh_sach_pk = (
        Phieukham.objects.filter(madd=dieuduong_obj)
        .select_related("mabn", "mabs")
        .order_by("-ngaykham")
    )

    context = {
        "dieuduong": dieuduong_obj,
        "danh_sach_bac_si": danh_sach_bac_si,
        "danh_sach_pk": danh_sach_pk,
        "hanhchinh_json": hanhchinh_json, # THÊM DỮ LIỆU HÀNH CHÍNH VÀO CONTEXT
    }

    return render(request, "dieuduong_dashboard.html", context)



def savebenhnhan(request):
    if request.method == "POST":
        
   
        user_id = get_authenticated_user_id(request)
        role, bacsi_obj, dieuduong_obj = get_user_role_and_object(user_id)
        
   
        if role == 'unknown':
          
            return JsonResponse({"error": "Lỗi xác thực: Người dùng không có quyền Bác sĩ hoặc Điều dưỡng."}, status=403)
        
        
   
        ho_ten_bn = request.POST.get("ho_ten_bn")
        gioi_tinh = request.POST.get("gioi_tinh")
        ngay_sinh = request.POST.get("ngay_sinh")
        sdt = request.POST.get("sdt")
        cccd = request.POST.get("cccd")
        bhyt = request.POST.get("bhyt")
        so_nha = request.POST.get("so_nha")

        ma_tinh = request.POST.get("ma_tinh") 
        ma_xa = request.POST.get("ma_xa")     

        nhiet_do = request.POST.get("nhiet_do")
        huyet_ap = request.POST.get("huyet_ap")
        can_nang = request.POST.get("can_nang")
        chieu_cao = request.POST.get("chieu_cao")

        
        mabn = generate_ma_bn()
        mapk = generate_ma_pk()

      
        mabs_fk = bacsi_obj if role == 'bacsi' else None
        madd_fk = dieuduong_obj if role == 'dieuduong' else None

        try:
            bn = Benhnhan.objects.create(
                mabn=mabn,
                hotenbn=ho_ten_bn,
                gioitinh=gioi_tinh,
                ngaysinh=ngay_sinh if ngay_sinh else None,
                sdt=sdt,
                cccd=cccd,
                sobhyt=bhyt,
                diachi=so_nha,
                matinh=ma_tinh,
                maxa=ma_xa,
            )
        except Exception as e:
             return JsonResponse({"status": "error", "message": f"Lỗi khi lưu Bệnh nhân: {str(e)}"}, status=500)


        # ====== LƯU PHIẾU KHÁM ======
        try:
            pk = Phieukham.objects.create(
                mapk=mapk,
                mabn=bn,
                mabs=mabs_fk,        
                madd=madd_fk,        
                ngaykham=now(),
                nhietdo=nhiet_do or None,
                huyetap=huyet_ap,
                cannang=can_nang or None,
                chieucao=chieu_cao or None,
                trangthai="Đã đăng ký"
            )
        except Exception as e:
             
             return JsonResponse({"status": "error", "message": f"Lỗi khi lưu Phiếu khám: {str(e)}"}, status=500)


        return JsonResponse({
            "status": "success",
            "message": f"Đã lưu bệnh nhân {mabn} & phiếu khám {mapk} thành công! Người tạo (Role: {role}) đã được gán.",
            "mabn": mabn,
            "mapk": mapk
        })

    return JsonResponse({"error": "Chỉ hỗ trợ POST"}, status=405)


def bacsi_dashboard(request):


    return render(request, "bacsi_dashboard.html")