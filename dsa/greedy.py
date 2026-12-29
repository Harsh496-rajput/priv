"""Backtracking and greedy practice: questions 186–188, 192–193, 196–200."""
import unittest


def subsets(values):
    """All positional subsets. O(n*2^n) time and output space."""
    out=[[]]
    for value in values:
        out += [part+[value] for part in out]
    return out


def unique_subsets(values):
    """Distinct subsets of a multiset; worst-case O(n*2^n) time/space."""
    out=[[]]
    start=0
    previous=object()
    for value in sorted(values):
        begin=start if value==previous else 0
        start=len(out)
        out += [part+[value] for part in out[begin:]]
        previous=value
    return out


def permutations(values):
    """Permute distinct values. O(n*n!) time/output space."""
    results=[]
    used=[False]*len(values)
    def visit(path):
        if len(path)==len(values):
            results.append(path[:]);return
        for i,v in enumerate(values):
            if not used[i]:
                used[i]=True;path.append(v);visit(path);path.pop();used[i]=False
    visit([])
    return results


def generate_parentheses(n):
    """Generate n matched pairs. O(n*Catalan(n)) output/time, O(n) working stack."""
    if n<0: raise ValueError('n must be nonnegative')
    out=[]
    def visit(text,opens,closes):
        if closes==n: out.append(text);return
        if opens<n: visit(text+'(',opens+1,closes)
        if closes<opens: visit(text+')',opens,closes+1)
    visit('',0,0)
    return out


def n_queens(n):
    """Return solutions as tuples of column positions. Backtracking, O(n*n!) upper-bound time."""
    if n<0: raise ValueError('n must be nonnegative')
    solutions=[]
    cols,diag1,diag2=set(),set(),set()
    def visit(row,path):
        if row==n:
            solutions.append(tuple(path));return
        for col in range(n):
            if col in cols or row-col in diag1 or row+col in diag2: continue
            cols.add(col);diag1.add(row-col);diag2.add(row+col);path.append(col)
            visit(row+1,path)
            path.pop();cols.remove(col);diag1.remove(row-col);diag2.remove(row+col)
    visit(0,[])
    return solutions


def _intervals(intervals):
    intervals=list(intervals)
    if any(a>b for a,b in intervals): raise ValueError('Invalid interval')
    return intervals


def activity_selection(intervals):
    """Choose maximum non-overlapping half-open activities by finish time. O(n log n)/O(n)."""
    items=_intervals(intervals)
    if any(a==b for a,b in items): raise ValueError('Activities require positive duration')
    selected=[]
    for start,end in sorted(items,key=lambda x:(x[1],x[0])):
        if not selected or start>=selected[-1][1]:
            selected.append((start,end))
    return selected


def merge_intervals(intervals):
    """Merge overlapping or touching closed intervals. O(n log n)/O(n)."""
    out=[]
    for a,b in sorted(_intervals(intervals)):
        if out and a<=out[-1][1]:
            out[-1]=(out[-1][0],max(b,out[-1][1]))
        else:
            out.append((a,b))
    return out


def min_interval_removals(intervals):
    """Minimum removals to keep non-overlapping half-open activities. O(n log n)/O(n)."""
    items=_intervals(intervals)
    return len(items)-len(activity_selection(items))


def can_jump(values):
    """Can reach last index with nonnegative jump lengths? O(n) time/O(1) space."""
    if any(step<0 for step in values): raise ValueError('Negative jump')
    farthest=0
    for i,step in enumerate(values):
        if i>farthest: return False
        farthest=max(farthest,i+step)
    return True


def gas_station(gas,cost):
    """Return a valid circular starting index, or -1. O(n) time/O(1) space."""
    if len(gas)!=len(cost): raise ValueError('Mismatched lengths')
    if not gas: return -1
    total=tank=start=0
    for i,(g,c) in enumerate(zip(gas,cost)):
        total+=g-c;tank+=g-c
        if tank<0: tank=0;start=i+1
    return start if total>=0 else -1


class GreedyTests(unittest.TestCase):
    def test_subsets(self):
        self.assertEqual(subsets([1,2]),[[],[1],[2],[1,2]])
        self.assertEqual(subsets([]),[[]])
        self.assertEqual({tuple(x) for x in unique_subsets([1,2,2])},{(),(1,),(2,),(1,2),(2,2),(1,2,2)})

    def test_permute(self):
        self.assertEqual(len(permutations([1,2,3])),6)
        self.assertEqual(permutations([]),[[]])

    def test_parentheses(self):
        self.assertEqual(len(generate_parentheses(3)),5)
        self.assertEqual(generate_parentheses(0),[''])

    def test_queens(self):
        self.assertEqual(set(n_queens(4)),{(1,3,0,2),(2,0,3,1)})
        self.assertEqual(n_queens(2),[])

    def test_activities(self):
        self.assertEqual(activity_selection([(1,3),(2,4),(3,5),(5,6)]),[(1,3),(3,5),(5,6)])
        self.assertEqual(min_interval_removals([(1,3),(2,4),(3,5)]),1)
        self.assertEqual(min_interval_removals([]),0)

    def test_merge(self):
        self.assertEqual(merge_intervals([(8,10),(1,3),(2,6),(10,12)]),[(1,6),(8,12)])
        self.assertEqual(merge_intervals([]),[])
        with self.assertRaises(ValueError): merge_intervals([(4,2)])

    def test_jump(self):
        self.assertTrue(can_jump([2,3,1,1,4]))
        self.assertFalse(can_jump([3,2,1,0,4]))
        self.assertTrue(can_jump([0]))

    def test_gas(self):
        self.assertEqual(gas_station([1,2,3,4,5],[3,4,5,1,2]),3)
        self.assertEqual(gas_station([2,3,4],[3,4,3]),-1)
        self.assertEqual(gas_station([],[]),-1)


if __name__=='__main__':
    unittest.main()
