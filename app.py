import re
import streamlit as st


def parse_input(text: str) -> list[str]:
    """
    Parse user input into a cleaned list of items.

    Supports:
    - one item per line
    - comma-separated values
    - mixed commas and newlines

    Empty values and extra spaces are removed.
    """
    if not text or not text.strip():
        return []

    tokens = re.split(r"[\n,]+", text)
    return [token.strip() for token in tokens if token.strip()]


def compare_lists(list1: list[str], list2: list[str]) -> dict[str, list[str]]:
    """
    Compare two lists ignoring order and duplicate entries.

    Returns:
        {
            "in_both": [...],
            "only_in_list_1": [...],
            "only_in_list_2": [...]
        }
    """
    set1 = set(list1)
    set2 = set(list2)

    return {
        "in_both": sorted(set1 & set2, key=str.lower),
        "only_in_list_1": sorted(set1 - set2, key=str.lower),
        "only_in_list_2": sorted(set2 - set1, key=str.lower),
    }


def render_bucket(title: str, items: list[str]) -> None:
    st.subheader(title)
    if items:
        for item in items:
            st.write(f"- {item}")
    else:
        st.write("_No items_")
    st.caption(f"Count: {len(items)}")


def main() -> None:
    st.set_page_config(page_title="List Comparison App", layout="wide")

    st.title("List Comparison App")
    st.write(
        "Enter items into both lists. You can separate items by **new lines**, "
        "**commas**, or a mix of both. The comparison ignores order and duplicates."
    )

    col1, col2 = st.columns(2)

    with col1:
        list1_text = st.text_area(
            "List 1",
            placeholder="Example:\napple\nbanana\norange",
            height=250,
        )

    with col2:
        list2_text = st.text_area(
            "List 2",
            placeholder="Example:\nbanana\norange\ngrape",
            height=250,
        )

    if st.button("Compare", type="primary"):
        list1 = parse_input(list1_text)
        list2 = parse_input(list2_text)

        results = compare_lists(list1, list2)

        st.markdown("---")
        st.header("Comparison Results")

        result_col1, result_col2, result_col3 = st.columns(3)

        with result_col1:
            render_bucket("In Both", results["in_both"])

        with result_col2:
            render_bucket("Only in List 1", results["only_in_list_1"])

        with result_col3:
            render_bucket("Only in List 2", results["only_in_list_2"])


if __name__ == "__main__":
    main()
