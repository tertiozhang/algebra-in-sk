"""Run independent, assertion-enabled experiments from any working directory."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
EXPERIMENTS = (
    "book_replay", "number_steps", "number_order", "number_choice",
    "number_contexts",
    "check_action_laws",
    "check_waiting_numbers", "waiting_infinity",
    "check_waiting_extensions", "unary_census",
    "waiting_basis", "check_waiting_identities",
    "check_sk_equations", "sk_lemma_library",
    "check_waiting_theories",
    "check_sk_consequence",
    "check_sk_premises",
    "check_sk_law_compression",
    "number_observation", "number_flip", "number_remainder", "number_division",
    "number_divisibility", "number_blocks", "number_profiles", "number_weights",
    "number_nested", "number_towers", "number_prefixes", "number_prefix_blocks",
    "diophantine_squares", "square_descent", "square_quarter", "square_guard",
    "square_questions", "square_orders", "square_moduli", "square_stars", "square_rewind",
    "square_windows", "square_grids", "square_covers", "square_brackets", "square_ties",
    "prime_readings", "euclid", "forward_steps", "partitions", "permutation_sign", "factoradic", "factorial_fraction", "prime_addition", "recover_sum", "ordered_sum", "shared_primes", "common_primes", "prime_scan", "prime_split", "divisor_moments", "step_origins", "step_balance", "step_lift", "corner_probes", "step_relations", "step_threshold", "divisor_degrees", "prime_edges",
    "prime_uniqueness", "prime_recovery", "prime_families", "necklaces", "pascal",
    "clock_meet", "rational_paths", "root_two", "quadratic_actions",
    "quadratic_primes", "signed_quadratics", "surjections", "period_inversion",
    "permutation_roots", "subtraction_roots", "missing_step", "step_counts",
    "step_questions", "step_probes", "step_numerals", "step_shapes", "step_series", "step_forks", "alternating_zeros", "minimal_option",
    "eraser_space", "eraser_slots", "eraser_saving",
    "action_monoids", "identity_words", "check_equation_units",
    "tower_numbers",
    "tower_hints",
    "prime_colors", "prime_decode", "prime_streams", "prime_questions", "prime_branches", "prime_memory",
    "prime_flip_cost", "prime_partners", "prime_crosscheck", "prime_screen",
    "prime_successor", "prime_staircase", "prime_checksum", "prime_proof",
    "prime_transport", "transfer_library", "prime_bridge", "prime_affine", "prime_monomials", "hidden_proof", "proof_words", "strict_means", "deep_cuts", "split_search", "wide_splits", "sum_probes", "goldbach_words", "shared_step", "prime_tables", "prime_steps", "phase_windows", "carry_queries", "three_carries", "carry_bound", "adaptive_carries", "prime_clocks", "clock_chains", "interval_carries", "prime_filter", "prime_cover", "linear_check", "dual_goals", "prime_layers", "prime_links", "sieve_states", "nested_tuples", "tuple_extensions", "sieve_limit", "sieve_cutoff", "three_reciprocals", "prime_coins", "prime_prune", "unique_sums", "inside_sums", "two_palettes", "thin_palettes", "seam_counts", "mirror_chains", "chain_tickets", "middle_pairs", "prime_symmetry", "rotation_paths", "lost_grid", "known_degree", "moment_gate", "mixed_moments", "overlap_weight", "edge_bound", "tree_states", "tree_copies", "tree_pairs", "tree_guards", "branch_ring", "peak_probe", "adaptive_probe", "response_period", "successor_lamps", "lamp_matching", "finite_views", "unitary_lamps", "split_overlaps", "four_splits", "split_sums", "split_counts", "short_packs", "divisor_gaps", "divisor_moves", "prime_reserve", "pair_clues", "prime_blocks", "prime_spacing", "factorial_tests", "digit_neighbors", "digit_weights", "gap_sums", "gap_obstructions", "gap_memory", "sk_choices", "choice_repairs", "choice_observer", "choice_maps", "abundant_marks", "power_marks", "forced_sums", "one_sided_sums", "divisor_labels", "split_residues", "split_switch", "prefix_meet", "prime_reverse", "prime_euclid", "prime_witness",
    "prime_clauses", "prime_three", "prime_graph", "prime_blind",
    "prime_iterator", "prime_census", "power_support", "prime_polynomials",
    "prime_orbits", "prime_formula_search", "prime_rotations", "sk_polynomial", "prime_rigidity", "prime_root_audit", "prime_elimination", "sk_matching", "sk_verdict", "sk_proof_cost", "sk_proof_compile", "sk_proof_rotation", "sk_shared_proof", "multiple_questions", "gcd_sums", "product_stride", "counting_cells", "necklace_layers", "necklace_roots",
    "one_law", "midpoints", "divisor_levels",
    "divisibility_product", "factorial_marks", "symmetric_card", "residue_pairs",
    "consecutive_runs", "coin_frontier", "zeckendorf", "addition_chains", "step_intervals", "schur_boxes", "schur_weights",
    "multiplication_labels", "successor_clues", "divisor_arrows", "coprime_cards",
    "coprime_quotient", "quotient_density", "signed_powers", "divisor_generators", "unit_fractions",
    "pythagorean", "inverse_sigma", "practical_numbers", "pascal_gcd", "pascal_cover",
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
    "integer_mean", "shared_picks",
    "primitive_roots",
    "root_lifts", "heap_probes", "ruler_distances", "semigroup_carries", "core_hooks",
    "triple_products", "prefix_paths", "fair_draws", "divisor_lamps", "divisor_chains", "prime_cutoffs", "missing_squares", "square_triples", "successor_tags", "window_products", "window_repair", "four_states", "divisor_noise", "anonymous_windows", "anonymous_powers", "hilbert_factors", "prufer_trees",
    "circle_order",
    "balance_weights", "domino_strips", "window_fibers", "power_twins", "chip_path", "colex_faces", "parking_flow", "patience_ranks", "factorial_zeros", "factorial_fiber", "perfect_divisors", "idempotent_splits", "power_arrivals", "power_meetings", "markov_routes", "cyclotomic_streams", "exact_covers", "fixed_divisors", "permutation_lifts", "visible_patches", "lattice_area", "degree_lists", "word_rings", "distinct_representatives", "prime_run", "prime_multiplier", "gcd_recovery", "prime_pairs", "gcd_windows", "distinct_cycles", "midy", "sparse_digits", "product_sum", "integer_complexity", "greedy_ratios", "late_labels", "opposite_divisors", "amicable", "repunit_orbits", "suffix_tests", "weird_numbers", "divisor_halves", "gcd_assignments", "pascal_lcm", "least_divisor_counts", "partition_alphabets",
    "fibonacci_entry", "pair_sums", "sum_boxes", "coin_gaps", "coin_pairs", "distinct_product", "decimal_tail", "factorial_unit", "hook_layers", "shuffle_probe", "lyndon", "cyclic_boxes", "two_readings", "distinct_squares", "product_windows",
    "forest_inverse",
    "triangular_pairs",
    "full_products",
    "full_multiples",
    "smooth_pairs",
    "square_subsets", "cube_products",
    "primitive_moves", "divisor_layers",
    "inverse_totients",
    "triangle_paths",
    "heron_grid",
    "cyclic_plane",
    "line_sums",
    "coprime_gaps",
    "count_separation", "parallel_counts", "carry_groups",
    "first_last", "rectangle_tests", "splice_compiler", "splice_costs",
    "square", "program_group", "cube_certificate", "partial_extensions",
    "observable_states", "row_factor", "hidden_groups", "color_capacity",
    "recover_builder", "uniform_recovery", "marked_cycle", "cycle_order", "first_mark",
    "stream_equality", "stream_integers", "quadratic_words", "free_products", "associativity_probe",
    "probe_grid", "copy_grid", "directional_words", "four_copies", "infinite_grid",
    "word_polynomials", "law_bundles", "folds", "merge_cost",
    "duplicate", "local_gates", "final_join",
    "shared_state", "probes", "joint_groups", "group_capacity", "closure_presentations",
    "require_idempotence", "carrier_change",
    "adjoin_zero", "hole_order", "coupled_holes", "rewrite_scope", "selector_quotient",
    "partial_reader", "internal_observation", "atlas",
    "semigroups", "laws", "check_synthesis", "check_equation_holes", "check_shortcuts", "paradox", "clock_bit",
    "adic_clock", "reuse/check", "transfer/verify",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-j", "--jobs", type=int, default=1,
                        help="independent experiment processes (default: 1)")
    jobs = parser.parse_args().jobs
    if jobs < 1:
        parser.error("jobs must be positive")
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)

    def run(name):
        path = ROOT / "research" / (name + ".py")
        return subprocess.run([sys.executable, "-B", str(path)], cwd=ROOT, env=env,
                              stdout=subprocess.PIPE if jobs > 1 else None)

    if jobs == 1:
        for name in EXPERIMENTS:
            print(f"\n--- {name} ---", flush=True)
            run(name).check_returncode()
    else:
        # Isolated processes, ordered stdout. Cancel queued work on failure.
        with ThreadPoolExecutor(max_workers=jobs) as executor:
            tasks = [executor.submit(run, name) for name in EXPERIMENTS]
            try:
                for name, task in zip(EXPERIMENTS,tasks):
                    result = task.result()
                    print(f"\n--- {name} ---", flush=True)
                    sys.stdout.buffer.write(result.stdout)
                    sys.stdout.buffer.flush()
                    result.check_returncode()
            finally:
                for task in tasks:
                    task.cancel()
    print(f"\nPassed {len(EXPERIMENTS)} experiments.")


if __name__ == "__main__":
    main()
