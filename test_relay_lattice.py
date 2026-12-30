import unittest
from relay_lattice import *

class RelayTests(unittest.TestCase):
    def test_graph_invariants_all_seeds(self):
        g=graph_base()
        self.assertEqual(len(bridge_edges(g)),18)
        self.assertTrue(all(a!=b for a,b in g))
        self.assertEqual(sorted(relay_counts(g).values()),[1]*18)
        for s in SEEDS:
            c,_=concentrate(g,s)
            self.assertEqual(signature(g),signature(c))
            self.assertEqual(len(g),len(c))
            self.assertEqual(sorted(relay_counts(c).values()),[3]*6)
            self.assertTrue(all(a!=b for a,b in c))
            self.assertEqual(c,concentrate(g,s)[0])
    def test_target_and_equal_loss(self):
        g,_=concentrate(graph_base(),SEEDS[0])
        for mode in ("target","random"):
            silent=silence_set(g,SEEDS[0],2,mode)
            self.assertEqual(len(silent),2)
            self.assertEqual(sum(i<57 for i in silent),1)
        self.assertEqual(sum(a in silence_set(g,SEEDS[0],2,"target") for a,b in bridge_edges(g)),6)
        for x in (g,graph_base()):
            edge6=remove_edges(x,SEEDS[0],6)
            self.assertEqual(len(bridge_edges(edge6)),12)
            self.assertEqual(len(x-edge6),6)
            self.assertEqual(len(bridge_edges(remove_edges(x,SEEDS[0],18))),0)
    def test_frozen_seed_and_no_relay(self):
        g=graph_base();seed=SEEDS[0]
        noise=example(seed,0,False)
        self.assertEqual(noise,example(seed,0,False))
        self.assertNotEqual(noise,example(seed,0,True))
        a=adjacency(remove_edges(g,seed,18))
        self.assertEqual(simulate(a,0,noise)[0],simulate(a,1,noise)[0])
    def test_centroid_and_accuracy(self):
        c=fit_centroids([(0,0),(2,0),(9,10),(11,10)],[0,0,1,1])
        self.assertEqual(c,((1,0),(10,10)))
        self.assertEqual(classify((9,9),c)[0],1)
        self.assertAlmostEqual(balanced([(0,0),(0,0),(0,1),(1,1)]),5/6)
    def test_fx_is_deterministic_with_mask(self):
        e=fx_events(2,123)
        self.assertEqual(e,fx_events(2,123))
        self.assertEqual(fx_summary(e,(0,2,5))[0],0)
        self.assertEqual(len(e),24)
        summary,rows=run_fx()
        self.assertEqual(len(rows),384)
        self.assertEqual(len(summary),4)
        self.assertTrue(all(0<=x["accuracy"]<=1 for x in summary))
if __name__=="__main__": unittest.main()
