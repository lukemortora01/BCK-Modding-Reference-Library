// HELPER-0007 | Illustrative, uncompiled. See HELPER-0007.md before adapting.
using System.Collections.Generic;

internal static class FoodCount
{
    // Local IDs supplied by the caller. Unmapped items belong to other handlers.
    internal static bool TryCount(IEnumerable<int> units,
        IDictionary<int, int> orderKeyByState, int requestedKey, int cap,
        out int count)
    {
        count = 0;
        if (units == null || orderKeyByState == null || cap < 1) return false;
        int total = 0;
        foreach (int state in units)
        {
            int key;
            if (!orderKeyByState.TryGetValue(state, out key) ||
                key != requestedKey) continue;
            if (total == cap) return false;
            total++;
        }
        count = total;
        return true;
    }
}
