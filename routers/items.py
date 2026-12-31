from fastapi import APIRouter, HTTPException
from models.item import Item, ItemColor, prod_items

router = APIRouter(prefix="/items", tags=["상품"])

# ====================================
# 경로 데코레이터
# http://127.0.0.1:8000/items/123
# 쿼리 매개변수 q : query
# search, keyword, prod_id ... (원하는 변수명 써도 됨)
# http://127.0.0.1:8000/items/123?q=a&price=1000
# ====================================
# @router.get("/{item_id}")
# def read_item(item_id: int, q: str | None = None, price: int = 1000): # None = 생략했을 때 초기 값
#     return {"item_id": item_id, "q": q, "price": price}

# 상품 id, 가격, 수량을 입력받아서 합계금액을 반환 라우터(GET 메서드)
# http://localhost:8000/items/order/1234?price=1000&qty=5
# @router.get("/order/{item_id}")
# def sum_price(item_id: int, price: int = 1000, qty: int = 1):
#     return {"sum_price": price * qty}

@router.get("/{item_id}", summary="개별 상품 조회")
def read_item(item_id: int) -> Item:
    if item_id not in prod_items:
        raise HTTPException(status_code=404, detail="없는 아이템입니다.")
    
    # DB에서 해당 item_id 쿼리 리턴되는 상품명을 반환
    # return Item(id=item_id, name="기계식 키보드")

    return prod_items[item_id]

# ====================================
# 상품 목록 조회 (GET)
# ====================================
@router.get("", summary="상품 목록 조회")
def read_items() -> list[Item]:
    items = list(prod_items.values())
    # TODO : DB Query 조회
    return items

# ====================================
# 상품 등록 (POST)
# ====================================
# prefix="/items"
# http://localhost:8000/items
# POST는 파라미터로 보내지 않음
@router.post("", summary="상품 등록", status_code=201)
def create_item(item: Item) -> Item:
    if item.id in prod_items:
        raise HTTPException(status_code=400, detail="이미 등록된 상품입니다.")

    # 딕셔너리[키] = 값 (키가 이미 있으면 수정, 없으면 추가) - Subscription 문법
    prod_items[item.id] = item
    return item