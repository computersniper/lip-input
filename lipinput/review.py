from .contracts import Candidate, Context, Ranker


def shortlist(items: tuple[Candidate, ...], context: Context = Context(),
              ranker: Ranker | None = None) -> tuple[Candidate, ...]:
    by_id = {c.id: c for c in items}
    if len(by_id) != len(items) or any(not c.id or not c.text.strip() for c in items):
        raise ValueError("invalid visual candidates")
    if items and ranker is not None:
        try:
            ids = ranker.order(items, context)
            if len(ids) == len(items) and set(ids) == set(by_id):
                return tuple(by_id[key] for key in ids[:3])
        except TimeoutError:
            pass
    return items[:3]


class Review:
    """One frozen shortlist. Only explicit confirmation returns text."""

    def __init__(self, items: tuple[Candidate, ...]):
        self.items = shortlist(items)
        self.selected: int | None = None
        self.closed = not self.items

    def highlight(self, index: int | None) -> None:
        if self.closed:
            raise RuntimeError("review closed")
        self.selected = None
        if index is not None and not 0 <= index < len(self.items):
            raise IndexError(index)
        self.selected = index

    def cancel(self) -> None:
        self.closed = True
        self.selected = None

    def confirm(self) -> str:
        if self.closed or self.selected is None:
            raise RuntimeError("no active selection")
        text = self.items[self.selected].text
        self.cancel()
        return text
