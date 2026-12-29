from decimal import Decimal, ROUND_DOWN

def split_equally(total_amount: Decimal, member_ids: list[int]) -> list[tuple[int, Decimal]]:
    count = len(member_ids)
    if count == 0:
        return []
    base_share = (total_amount / Decimal(count)).quantize(Decimal("0.01"), rounding=ROUND_DOWN)
    remainder = total_amount - (base_share * count)
    shares = []
    for i, user_id in enumerate(member_ids):
        # Add the remaining paisa/cent to the last member so the total is exact
        share = base_share + remainder if i == count - 1 else base_share
        shares.append((user_id, share))
    return shares