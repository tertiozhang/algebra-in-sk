"""Run independent, assertion-enabled experiments from any working directory."""
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
EXPERIMENTS = (
    "book_replay", "number_steps", "number_order", "number_choice",
    "number_observation", "number_flip", "number_remainder", "number_division",
    "number_divisibility", "number_blocks", "number_profiles", "number_weights",
    "number_nested", "number_towers", "number_prefixes", "number_prefix_blocks",
    "diophantine_squares", "square_descent", "square_quarter", "square_guard",
    "square_questions", "square_orders", "square_moduli", "square_stars", "square_rewind",
    "square_windows", "square_grids", "square_covers", "square_brackets", "square_ties",
    "prime_readings", "euclid", "forward_steps", "partitions", "permutation_sign", "necklaces", "pascal",
    "clock_meet", "rational_paths", "root_two", "quadratic_actions",
    "quadratic_primes", "signed_quadratics", "surjections", "period_inversion",
    "permutation_roots", "subtraction_roots", "one_law", "midpoints", "divisor_levels",
    "divisibility_product", "factorial_marks", "symmetric_card", "residue_pairs",
    "consecutive_runs", "coin_frontier", "zeckendorf", "addition_chains", "unit_fractions",
    "pythagorean", "inverse_sigma", "practical_numbers", "pascal_gcd",
    "strong_divisibility", "lucas_triangle", "zero_returns", "diagonal_hooks", "franklin",
    "path_parity",
    "kummer_blocks",
    "repetends",
    "wythoff",
    "difference_clocks",
    "catalan",
    "carmichael",
    "wilson",
    "four_squares",
    "harmonic",
    "integer_mean",
    "primitive_roots",
    "root_lifts", "heap_probes", "ruler_distances", "semigroup_carries", "core_hooks",
    "triple_products", "prefix_paths", "fair_draws", "divisor_lamps", "hilbert_factors", "prufer_trees",
    "circle_order",
    "balance_weights", "domino_strips", "window_fibers", "power_twins", "chip_path", "colex_faces", "parking_flow", "patience_ranks", "factorial_zeros", "perfect_divisors", "idempotent_splits", "power_arrivals", "markov_routes", "cyclotomic_streams", "exact_covers", "fixed_divisors", "permutation_lifts", "visible_patches", "lattice_area", "degree_lists", "word_rings", "distinct_representatives", "gcd_assignments", "pascal_lcm", "least_divisor_counts", "partition_alphabets",
    "fibonacci_entry", "pair_sums", "sum_boxes", "distinct_squares", "product_windows",
    "forest_inverse",
    "triangular_pairs",
    "full_products",
    "full_multiples",
    "smooth_pairs",
    "square_subsets",
    "primitive_moves",
    "inverse_totients",
    "triangle_paths",
    "heron_grid",
    "cyclic_plane",
    "coprime_gaps",
    "count_separation", "parallel_counts", "carry_groups",
    "first_last", "square", "program_group", "cube_certificate", "partial_extensions",
    "observable_states", "row_factor", "hidden_groups", "color_capacity",
    "recover_builder", "uniform_recovery", "marked_cycle", "cycle_order", "first_mark",
    "stream_equality", "stream_integers", "quadratic_words", "free_products", "associativity_probe",
    "probe_grid", "copy_grid", "directional_words", "four_copies", "infinite_grid",
    "word_polynomials", "law_bundles", "folds", "merge_cost",
    "duplicate", "local_gates", "final_join",
    "shared_state", "probes", "joint_groups", "require_idempotence", "carrier_change",
    "adjoin_zero", "hole_order", "coupled_holes", "rewrite_scope", "selector_quotient",
    "partial_reader", "internal_observation", "atlas",
    "semigroups", "laws", "check_synthesis", "paradox", "clock_bit",
    "adic_clock", "reuse/check", "transfer/verify",
)


def main():
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    for name in EXPERIMENTS:
        path = ROOT / "research" / (name + ".py")
        print(f"\n--- {name} ---", flush=True)
        subprocess.run([sys.executable, "-B", str(path)], cwd=ROOT, env=env, check=True)
    print(f"\nPassed {len(EXPERIMENTS)} experiments.")


if __name__ == "__main__":
    main()
