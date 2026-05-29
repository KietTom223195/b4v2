# -*- coding: utf-8 -*-
"""
BÀI TẬP LỚN: TỐI ƯU HÓA TUYẾN ĐƯỜNG DU LỊCH BẰNG GIẢI THUẬT DI TRUYỀN (GA)
Môn học: Tối ưu hóa / Trí tuệ nhân tạo
Sinh viên thực hiện: tự code tay không dùng thư viện DEAP/PyGAD
"""

import math
import random

# ==========================================
# 1. KHAI BÁO DỮ LIỆU ĐỀ BÀI (10 ĐỊA ĐIỂM)
# ==========================================
LOCATIONS = {
    0: {"name": "Hà Nội", "x": 20, "y": 40},
    1: {"name": "Hạ Long (Quảng Ninh)", "x": 35, "y": 38},
    2: {"name": "Sapa (Lào Cai)", "x": 5, "y": 55},
    3: {"name": "Ninh Bình", "x": 18, "y": 32},
    4: {"name": "Phong Nha (Quảng Bình)", "x": 25, "y": 10},
    5: {"name": "Huế", "x": 32, "y": 5},
    6: {"name": "Đà Nẵng", "x": 38, "y": 2},
    7: {"name": "Mai Châu (Hòa Bình)", "x": 10, "y": 38},
    8: {"name": "Đảo Cát Bà (Hải Phòng)", "x": 33, "y": 35},
    9: {"name": "Hà Giang", "x": 12, "y": 58}
}

# Tham số cấu hình GA theo đề bài
POP_SIZE = 100          # Kích thước quần thể
CROSSOVER_RATE = 0.8    # Tỉ lệ lai ghép
MUTATION_RATE = 0.05    # Tỉ lệ đột biến
NUM_GENERATIONS = 500   # Số thế hệ dừng
TOURNAMENT_SIZE = 5     # Kích thước giải đấu chọn lọc k=5

# ==========================================
# 2. CÁC HÀM TOÁN HỌC & ĐÁNH GIÁ ĐỘ THÍCH NGHI
# ==========================================
def tinh_khoang_cach(id1, id2):
    """Tính khoảng cách Euclide giữa 2 địa điểm theo tọa độ X, Y"""
    loc1 = LOCATIONS[id1]
    loc2 = LOCATIONS[id2]
    return math.sqrt((loc2["x"] - loc1["x"])**2 + (loc2["y"] - loc1["y"])**2)

def tinh_tong_quang_duong(route):
    """
    Tính tổng quãng đường của hành trình lặp (tour)
    Hành trình đầy đủ dài 10 phần tử: [0, gen1, gen2, ..., gen8, 0]
    """
    dist = 0.0
    for i in range(len(route) - 1):
        dist += tinh_khoang_cach(route[i], route[i+1])
    return dist

def tinh_fitness(route):
    """
    Hàm thích nghi (Fitness) tỷ lệ nghịch với tổng quãng đường di chuyển.
    Fitness = 1 / Tổng quãng đường
    """
    dist = tinh_tong_quang_duong(route)
    return 1.0 / dist if dist > 0 else 0.0

# ==========================================
# 3. KHỞI TẠO QUẦN THỂ BAN ĐẦU
# ==========================================
def khoi_tao_quan_the():
    """
    Tạo ngẫu nhiên POP_SIZE cá thể.
    Mỗi cá thể là mảng 10 phần tử: đầu và cuối là 0, 8 phần tử giữa là hoán vị ngẫu nhiên từ 1 đến 9.
    """
    quan_the = []
    cac_diem_giua = list(range(1, 10)) # [1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    for _ in range(POP_SIZE):
        # Sao chép và xáo trộn các điểm trung gian
        giua_shuffled = cac_diem_giua.copy()
        random.shuffle(giua_shuffled)
        
        # Ghép thành hành trình hoàn chỉnh: bắt đầu và kết thúc tại 0 (Hà Nội)
        cá_thể = [0] + giua_shuffled + [0]
        quan_the.append(cá_thể)
        
    return quan_the

# ==========================================
# 4. TOÁN TỬ CHỌN LỌC (TOURNAMENT SELECTION)
# ==========================================
def chon_loc_giai-dau(quan_the, k=5):
    """
    Chọn lọc giải đấu (Tournament Selection):
    Chọn ngẫu nhiên k=5 cá thể từ quần thể, trả về cá thể có độ thích nghi cao nhất (Fitness lớn nhất).
    """
    doi_thu = random.sample(quan_the, k)
    best_candidate = max(doi_thu, key=tinh_fitness)
    return best_candidate.copy()

# ==========================================
# 5. TOÁN TỬ LAI GHÉP (ORDERED CROSSOVER - OX)
# ==========================================
def lai_ghep_ox(parentA, parentB):
    """
    Phép lai ghép có thứ tự (Ordered Crossover - OX) cho bài toán hoán vị.
    Chỉ thực hiện lai ghép phần gen trung gian (từ index 1 đến 8), giữ nguyên 0 ở hai đầu.
    """
    # Nếu không thỏa mãn tỉ lệ lai ghép, trả về bản sao của bố mẹ
    if random.random() > CROSSOVER_RATE:
        return parentA.copy(), parentB.copy()

    # Tách phần gen trung gian cần lai ghép (độ dài 9)
    genesA = parentA[1:10]
    genesB = parentB[1:10]
    size = len(genesA)
    
    # Khởi tạo con trống
    childA_genes = [None] * size
    childB_genes = [None] * size
    
    # Chọn ngẫu nhiên 2 điểm cắt
    pt1 = random.randint(0, size - 2)
    pt2 = random.randint(pt1 + 1, size - 1)
    
    # Sao chép phân đoạn được chọn từ bố sang con A, mẹ sang con B
    for i in range(pt1, pt2 + 1):
        childA_genes[i] = genesA[i]
        childB_genes[i] = genesB[i]
        
    # Hàm điền các gen còn lại theo thứ tự xoay vòng từ bố/mẹ đối diện
    def dien_gen_con_lai(child_genes, parent_genes, end_pt):
        size_len = len(child_genes)
        child_ptr = (end_pt + 1) % size_len
        parent_ptr = (end_pt + 1) % size_len
        
        for _ in range(size_len):
            gene_candidate = parent_genes[parent_ptr]
            # Nếu gen chưa tồn tại trong con thì điền vào
            if gene_candidate not in child_genes:
                child_genes[child_ptr] = gene_candidate
                child_ptr = (child_ptr + 1) % size_len
            parent_ptr = (parent_ptr + 1) % size_len

    dien_gen_con_lai(childA_genes, genesB, pt2)
    dien_gen_con_lai(childB_genes, genesA, pt2)
    
    # Lắp ráp lại hành trình hoàn chỉnh với Hà Nội (0) ở hai đầu
    childA = [0] + childA_genes + [0]
    childB = [0] + childB_genes + [0]
    
    return childA, childB

# ==========================================
# 6. TOÁN TỬ ĐỘT BIẾN (SWAP MUTATION)
# ==========================================
def dot_bien_hoan_doi(route):
    """
    Đột biến hoán đổi (Swap Mutation):
    Chọn ngẫu nhiên 2 vị trí trong phần gen trung gian (index từ 1 đến 8) và hoán đổi chúng.
    """
    mutated_route = route.copy()
    
    # Duyệt qua từng gen trung gian để xét tỉ lệ đột biến
    # Theo chuẩn GA, đột biến có thể áp dụng cho cả cá thể hoặc cho từng gen.
    # Ở đây ta xét đột biến trên cả cá thể: nếu random < MUTATION_RATE thì thực hiện đổi chỗ 2 gen ngẫu nhiên.
    if random.random() < MUTATION_RATE:
        # Chọn ngẫu nhiên 2 chỉ số khác nhau trong khoảng [1, 8]
        idx1, idx2 = random.sample(range(1, 9), 2)
        # Đổi chỗ
        mutated_route[idx1], mutated_route[idx2] = mutated_route[idx2], mutated_route[idx1]
        
    return mutated_route

# ==========================================
# 7. VÒNG LẶP TIẾN HÓA GA CHÍNH (MAIN GA LOOP)
# ==========================================
def chay_giai_thuat_di_truyen():
    # Bước 1: Khởi tạo quần thể ban đầu
    quan_the = khoi_tao_quan_the()
    
    # Tìm cá thể tốt nhất thế hệ đầu tiên
    best_init = min(quan_the, key=tinh_tong_quang_duong)
    best_dist_init = tinh_tong_quang_duong(best_init)
    
    print("=" * 60)
    print("BẮT ĐẦU CHẠY GIẢI THUẬT DI TRUYỀN TỐI ƯU HÓA TUYẾN ĐƯỜNG")
    print(f"Thế hệ 1: Lộ trình tốt nhất: {best_init}")
    print(f"         Tổng quãng đường: {best_dist_init:.2f} (độ thích nghi: {tinh_fitness(best_init):.6f})")
    print("=" * 60)
    
    best_overall = best_init.copy()
    best_dist_overall = best_dist_init

    # Tiến hóa qua 500 thế hệ
    for generation in range(1, NUM_GENERATIONS + 1):
        new_quan_the = []
        
        # Áp dụng cơ chế tinh hoa (Elitism): giữ lại cá thể tốt nhất sang thế hệ sau
        best_current = min(quan_the, key=tinh_tong_quang_duong)
        new_quan_the.append(best_current.copy())
        
        # Tạo phần còn lại của quần thể mới
        while len(new_quan_the) < POP_SIZE:
            # Chọn lọc bố mẹ
            parent1 = chon_loc_giai_dau(quan_the, TOURNAMENT_SIZE)
            parent2 = chon_loc_giai_dau(quan_the, TOURNAMENT_SIZE)
            
            # Lai ghép
            child1, child2 = lai_ghep_ox(parent1, parent2)
            
            # Đột biến
            child1 = dot_bien_hoan_doi(child1)
            child2 = dot_bien_hoan_doi(child2)
            
            new_quan_the.append(child1)
            if len(new_quan_the) < POP_SIZE:
                new_quan_the.append(child2)
                
        # Cập nhật quần thể
        quan_the = new_quan_the
        
        # Đánh giá thế hệ hiện tại
        best_current = min(quan_the, key=tinh_tong_quang_duong)
        dist_current = tinh_tong_quang_duong(best_current)
        
        if dist_current < best_dist_overall:
            best_overall = best_current.copy()
            best_dist_overall = dist_current
            
        # In kết quả mỗi 50 thế hệ
        if generation % 50 == 0:
            print(f"Thế hệ {generation:3d}: Lộ trình tốt nhất: {best_current} -> Quãng đường: {dist_current:.2f} km")

    # In kết quả tối ưu cuối cùng ở thế hệ 500
    print("=" * 60)
    print("KẾT QUẢ TỐI ƯU CUỐI CÙNG (THẾ HỆ 500):")
    print(f"Tổng số km di chuyển ngắn nhất: {best_dist_overall:.2f} km")
    print("Chi tiết lộ trình tối ưu:")
    
    # Tạo chuỗi tên địa điểm tiếng Việt đầy đủ
    ten_dia_diem_tour = [LOCATIONS[i]["name"] for i in best_overall]
    route_str = " -> ".join(ten_dia_diem_tour)
    print(route_str)
    print("=" * 60)

if __name__ == "__main__":
    # Đặt seed để có kết quả ổn định hoặc chạy ngẫu nhiên tự nhiên
    # random.seed(42)
    chay_giai_thuat_di_truyen()
