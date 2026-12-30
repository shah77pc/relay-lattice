import unittest
import baseline_reference as b
import followup as f

class FollowupTests(unittest.TestCase):
    def test_seed_banks_disjoint(self):
        self.assertEqual(len(f.PILOT),4);self.assertEqual(len(f.HELD),8)
        self.assertFalse(set(f.PILOT)&set(f.HELD))
        self.assertFalse((set(f.PILOT)|set(f.HELD))&set(b.SEEDS))
    def test_fixed_signed_degrees_widths(self):
        baseline=b.graph_base()
        for s in f.PILOT+f.HELD:
            for w in f.WIDTHS:
                g=f.concentrate_width(baseline,s,w)
                self.assertEqual(b.signature(g),b.signature(baseline))
                self.assertEqual(len(b.bridge_edges(g)),18)
                self.assertEqual(len(b.relay_counts(g)),2*w)
                self.assertEqual(g,f.concentrate_width(baseline,s,w))
    def test_pilot_selection_predeclared(self):
        rows=[dict(width=w,gate=(w>=4 and i!=3)) for w in f.WIDTHS for i in range(4)]
        self.assertEqual(f.choose(rows)["selected_width"],4)
        for r in rows:r["gate"]=False
        result=f.choose(rows);self.assertEqual(result["selected_width"],6);self.assertFalse(result["pilot_gate_passed"])
    def test_gate(self):
        self.assertTrue(f.gate(.85,.90));self.assertFalse(f.gate(.78,.85));self.assertFalse(f.gate(.85,1))
    def test_reference_no_relay_and_frozen_decoder(self):
        g=b.graph_base();s=f.PILOT[0];training,testing=f.cached_noises(s)
        intact=f.fit_eval(g,training,testing)
        x,y,_,_=f.features(b.remove_edges(g,s,18),testing)
        accuracy,_,_=f.predict(x,y,intact["c"])
        self.assertEqual(accuracy,.5)
if __name__=="__main__":unittest.main()
