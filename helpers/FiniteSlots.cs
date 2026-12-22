// HELPER-0008 | Illustrative, uncompiled. See HELPER-0008.md before adapting.
using System.Collections.Generic;

internal static class FiniteSlots
{
    internal static int Find(IList<bool> occupied, bool returning)
    {
        if (occupied == null) return -1;
        for (int i = 0; i < occupied.Count; i++)
        {
            int slot = returning ? occupied.Count - 1 - i : i;
            if (occupied[slot] != returning) return slot;
        }
        return -1;
    }
}
