"""Export the finite actions of closed SK programs for the GitHub Pages atlas."""
import argparse
import json
from itertools import product
from pathlib import Path

from analyze import fmt, next_sk
from clock_bit import F, T, NOT, S, K, abstract, app, leaves
from first_last import PAIR, JOIN, normalize
from joint_groups import examples, measure, reduce_sk
from require_idempotence import constraints, narrow, replay
from transfer.terms import size
from carrier_change import witness
from adjoin_zero import repaired
from rewrite_scope import PROBE, READER, demonstrate
from partial_reader import L, compare
from internal_observation import demonstrate as guarded
from coupled_holes import replay as replay_product
from merge_cost import gates
from square import compose, five_laws, rectangle, symmetries
from law_bundles import profile, signature
from program_group import build as program_group
from cube_certificate import compare as cube_costs
from partial_extensions import build as extensions
from observable_states import build as observable_states
from row_factor import build as addition_cases
from hidden_groups import build as hidden_groups
from color_capacity import build as color_capacity
from recover_builder import build as recover_builder
from uniform_recovery import build as uniform_recovery
from marked_cycle import build as cycle_profiles, reset_cost
from cycle_order import orders
from count_separation import examples as count_examples
from parallel_counts import examples as parallel_examples
from carry_groups import build as carry_groups
from book_replay import cell
from natural_numbers import build as natural_numbers
from number_steps import extend as add_number_tests
from number_order import extend as add_order
from number_choice import build as number_choice
from number_observation import build as number_parity
from number_flip import build as number_flip
from number_remainder import build as number_remainder
from number_division import build as number_division
from number_divisibility import build as number_divisibility
from number_blocks import build as number_blocks
from number_profiles import build as number_profiles
from number_weights import build as number_weights
from number_nested import build as number_nested
from number_prefixes import build as number_prefixes
from diophantine_squares import build as squares
from square_descent import build as descent
from square_quarter import build as quarters
from square_guard import build as guard
from square_questions import build as questions
from square_orders import build as square_orders
from square_moduli import build as square_moduli
from square_stars import build as square_stars
from square_rewind import build as square_rewind
from square_windows import build as square_windows
from square_grids import build as square_grids
from square_brackets import build as square_brackets
from square_ties import build as square_ties
from prime_readings import build as prime_readings
from euclid import build as euclid
from forward_steps import build as forward_steps
from partitions import build as partition_terms
from permutation_sign import build as permutation_terms
from factoradic import build as factoradic_terms
from factorial_fraction import build as fraction_digit_terms
from prime_addition import build as prime_addition_terms
from forced_sums import build as forced_sum_terms
from recover_sum import build as recover_sum_terms
from ordered_sum import build as ordered_sum_terms
from one_sided_sums import build as one_sided_terms
from shared_primes import build as shared_prime_terms
from common_primes import build as common_prime_terms
from prime_scan import build as prime_scan_terms
from prime_split import build as prime_split_terms
from divisor_moments import build as divisor_moment_terms
from step_balance import build as step_balance_terms
from step_relations import build as step_relation_terms
from divisor_degrees import build as divisor_degree_terms
from prime_edges import build as prime_edge_terms
from prime_families import build as prime_family_terms
from necklaces import build as necklace_terms
from pascal import build as pascal_terms
from pascal_cover import build as pascal_cover_terms
from pascal_gcd import build as pascal_gcd_terms
from strong_divisibility import build as strong_terms
from lucas_triangle import build as lucas_triangle_terms
from zero_returns import build as zero_return_terms
from diagonal_hooks import build as diagonal_hook_terms
from franklin import build as franklin_terms
from path_parity import build as path_parity_terms
from kummer_blocks import build as kummer_terms
from repetends import build as repetend_terms
from wythoff import build as wythoff_terms
from difference_clocks import build as difference_terms
from catalan import build as catalan_terms
from carmichael import build as carmichael_terms
from wilson import build as wilson_terms
from four_squares import build as four_square_terms
from harmonic import build as harmonic_terms
from integer_mean import build as integer_mean_terms
from shared_picks import build as shared_pick_terms
from primitive_roots import build as primitive_root_terms
from root_lifts import build as root_lift_terms
from heap_probes import build as heap_probe_terms
from ruler_distances import build as ruler_terms
from semigroup_carries import build as semigroup_terms
from core_hooks import build as core_hook_terms
from triple_products import build as triple_product_terms
from prefix_paths import build as prefix_path_terms
from fair_draws import build as fair_draw_terms
from divisor_chains import build as divisor_chain_terms
from prime_cutoffs import build as prime_cutoff_terms
from divisor_lamps import build as divisor_lamp_terms
from prufer_trees import build as prufer_tree_terms
from parking_flow import build as parking_flow_terms
from patience_ranks import build as patience_rank_terms
from factorial_zeros import build as factorial_zero_terms
from factorial_fiber import build as factorial_fiber_terms
from perfect_divisors import build as perfect_divisor_terms
from idempotent_splits import build as idempotent_split_terms
from power_arrivals import build as power_arrival_terms
from power_meetings import build as power_meeting_terms
from missing_step import build as missing_step_terms
from step_numerals import build as step_numeral_terms
from alternating_zeros import build as alternating_zero_terms
from eraser_saving import build as eraser_terms
from identity_words import build as identity_word_terms
from tower_hints import build as tower_hint_terms
from prime_colors import build as prime_color_terms
from prime_streams import build as prime_stream_terms
from prime_questions import build as question_terms
from prime_branches import build as branch_terms
from prime_memory import build as prime_memory_terms
from prime_checksum import build as prime_checksum_terms
from prime_witness import FUSED as prime_witness_term
from transfer_library import terms as transfer_library_terms
from prime_bridge import terms as prime_bridge_terms
from prime_affine import terms as prime_affine_terms
from prime_monomials import terms as prime_monomial_terms
from successor_lamps import terms as successor_lamps_terms
from lamp_matching import terms as lamp_matching_terms
from finite_views import terms as finite_views_terms
from unitary_lamps import terms as unitary_lamps_terms
from split_overlaps import terms as split_overlaps_terms
from four_splits import terms as four_splits_terms
from split_sums import terms as split_sums_terms
from split_counts import terms as split_counts_terms
from split_residues import build as split_residue_terms
from split_switch import build as split_switch_terms
from four_states import build as four_state_terms
from short_packs import terms as short_packs_terms
from divisor_gaps import terms as divisor_gaps_terms
from divisor_moves import terms as divisor_moves_terms
from prime_reserve import terms as prime_reserve_terms
from pair_clues import terms as pair_clues_terms
from prime_spacing import terms as prime_spacing_terms
from sk_choices import terms as sk_choices_terms
from choice_observer import display as choice_display
from gap_sums import terms as gap_sums_terms
from prefix_meet import terms as prefix_meet_terms
from digit_weights import terms as digit_weights_terms
from digit_neighbors import terms as digit_neighbors_terms
from factorial_tests import terms as factorial_tests_terms
from response_period import terms as response_period_terms
from adaptive_probe import terms as adaptive_probe_terms
from peak_probe import terms as peak_probe_terms
from branch_ring import terms as branch_ring_terms
from tree_guards import terms as tree_guards_terms
from tree_pairs import terms as tree_pairs_terms
from tree_copies import terms as tree_copies_terms
from tree_states import terms as tree_states_terms
from edge_bound import terms as edge_bound_terms
from overlap_weight import terms as overlap_weight_terms
from mixed_moments import terms as mixed_moments_terms
from moment_gate import terms as moment_gate_terms
from known_degree import terms as known_degree_terms
from lost_grid import terms as lost_grid_terms
from rotation_paths import terms as rotation_path_terms
from prime_symmetry import terms as symmetry_terms
from chain_tickets import terms as chain_ticket_terms
from mirror_chains import terms as mirror_chain_terms
from seam_counts import terms as seam_count_terms
from thin_palettes import terms as thin_palette_terms
from two_palettes import terms as two_palette_terms
from unique_sums import terms as unique_sum_terms
from prime_prune import terms as prime_prune_terms
from prime_coins import terms as prime_coin_terms
from three_reciprocals import terms as three_reciprocal_terms
from sieve_cutoff import terms as sieve_cutoff_terms
from sieve_limit import terms as sieve_limit_terms
from tuple_extensions import terms as tuple_extension_terms
from nested_tuples import terms as nested_tuple_terms
from sieve_states import terms as sieve_state_terms
from prime_links import terms as prime_link_terms
from dual_goals import terms as dual_goal_terms
from linear_check import terms as linear_check_terms
from prime_cover import terms as prime_cover_terms
from prime_filter import terms as prime_filter_terms
from interval_carries import terms as interval_carry_terms
from clock_chains import terms as clock_chain_terms
from prime_clocks import terms as prime_clock_terms
from adaptive_carries import terms as adaptive_carry_terms
from carry_queries import terms as carry_query_terms
from phase_windows import terms as phase_window_terms
from prime_steps import terms as prime_step_terms
from prime_tables import terms as prime_table_terms
from goldbach_words import terms as goldbach_word_terms
from sum_probes import terms as sum_probe_terms
from wide_splits import terms as wide_split_terms
from split_search import terms as split_search_terms
from deep_cuts import terms as deep_cut_terms
from strict_means import terms as strict_mean_terms
from proof_words import terms as proof_word_terms
from hidden_proof import terms as hidden_proof_terms
from power_support import INCLUDED as power_support_term
from multiple_questions import terms as multiple_question_terms
from gcd_sums import terms as gcd_sum_terms
from product_stride import terms as product_stride_terms
from counting_cells import terms as counting_cell_terms
from necklace_layers import terms as necklace_layer_terms
from necklace_roots import terms as necklace_root_terms
from sk_verdict import web_terms as proof_pair_terms
from prime_rotations import FAST, SHORT, compile_test, table as prime_rotation_table
from markov_routes import build as markov_route_terms
from cyclotomic_streams import build as cyclotomic_terms
from exact_covers import build as cover_terms
from fixed_divisors import build as fixed_divisor_terms
from permutation_lifts import build as permutation_lift_terms
from visible_patches import build as visible_patch_terms
from lattice_area import build as lattice_area_terms
from degree_lists import build as degree_list_terms
from word_rings import build as word_ring_terms
from distinct_representatives import build as representative_terms
from prime_run import build as prime_run_terms
from prime_multiplier import build as multiplier_terms
from product_sum import build as product_sum_terms
from integer_complexity import build as complexity_terms
from greedy_ratios import build as ratio_terms
from late_labels import build as late_label_terms
from opposite_divisors import build as opposite_terms
from repunit_orbits import build as repunit_terms
from suffix_tests import build as suffix_terms
from weird_numbers import build as weird_terms
from divisor_halves import build as divisor_half_terms
from amicable import build as amicable_term
from gcd_assignments import build as gcd_assignment_terms
from pascal_lcm import build as pascal_lcm_terms
from least_divisor_counts import build as least_divisor_terms
from fibonacci_entry import build as fibonacci_entry_terms
from pair_sums import build as pair_sum_terms
from sum_boxes import build as sum_box_terms
from coin_gaps import build as coin_gap_terms
from coin_pairs import build as coin_pair_terms
from distinct_product import build as distinct_product_terms
from decimal_tail import build as decimal_terms
from factorial_unit import build as unit_digit_terms
from hook_layers import build as hook_terms
from shuffle_probe import build as shuffle_terms
from lyndon import build as lyndon_terms
from cyclic_boxes import build as cyclic_box_terms
from two_readings import build as two_reading_terms
from distinct_squares import build as distinct_square_terms
from product_windows import build as product_window_terms
from forest_inverse import build as forest_inverse_terms
from triangular_pairs import build as triangular_pair_terms
from full_products import build as full_product_terms
from full_multiples import build as full_multiple_terms
from smooth_pairs import build as smooth_pair_terms
from square_subsets import build as square_subset_terms
from cube_products import build as cube_product_terms
from primitive_moves import build as primitive_move_terms
from divisor_layers import build as divisor_layer_terms
from inverse_totients import build as inverse_totient_terms
from triangle_paths import build as triangle_path_terms
from heron_grid import build as heron_grid_terms
from cyclic_plane import build as cyclic_plane_terms
from line_sums import build as line_sum_terms
from coprime_gaps import build as coprime_gap_terms, word as coprime_word
from partition_alphabets import build as partition_alphabet_terms
from colex_faces import build as colex_face_terms
from chip_path import build as chip_path_terms
from power_twins import build as power_twin_terms
from window_fibers import build as window_fiber_terms
from domino_strips import build as domino_strip_terms
from balance_weights import build as balance_weight_terms
from circle_order import build as circle_order_terms
from hilbert_factors import build as hilbert_factor_terms
from clock_meet import build as clock_meet_terms
from rational_paths import build as rational_terms
from root_two import build as root_two_terms
from quadratic_actions import build as quadratic_terms
from quadratic_primes import build as quadratic_prime_terms
from signed_quadratics import build as signed_terms
from surjections import build as surjection_terms
from period_inversion import build as period_terms
from permutation_roots import build as permutation_root_terms
from subtraction_roots import build as subtraction_root_terms
from one_law import build as one_law_terms
from midpoints import build as midpoint_terms
from divisor_levels import build as level_terms
from divisor_labels import build as divisor_label_terms
from divisibility_product import build as divisibility_product_terms
from factorial_marks import build as factorial_mark_terms
from abundant_marks import build as abundant_mark_terms
from symmetric_card import build as symmetric_card_terms
from residue_pairs import build as residue_pair_terms
from consecutive_runs import build as consecutive_run_terms
from coin_frontier import build as coin_frontier_terms
from zeckendorf import build as zeckendorf_terms
from addition_chains import build as chain_terms
from step_intervals import build as interval_terms
from divisor_generators import build as divisor_generator_terms
from signed_powers import build as signed_power_terms
from schur_boxes import build as schur_terms
from unit_fractions import build as fraction_terms
from pythagorean import build as triangle_terms
from inverse_sigma import build as sigma_terms
from practical_numbers import build as practical_terms
from first_mark import build as first_mark
from stream_equality import build as streams
from stream_integers import build as integers
from quadratic_words import build as quadratic
from free_products import build as free_products
from associativity_probe import build as associativity_probe
from probe_grid import build as probe_grid
from copy_grid import build as copy_grid
from directional_words import build as directional_words
from four_copies import build as four_copies
from infinite_grid import build as infinite_grid
from word_polynomials import build as word_polynomials


OUT = Path(__file__).resolve().parents[1] / "docs" / "actions.js"


def programs():
    a, b = ("p", T), ("p", F)
    def pair(u, v):
        return abstract("p", app(PAIR, u, v))
    swap = pair(b, a)
    x, y, z = (abstract("xyz", name) for name in "xyz")
    return {
        "left": (2, 2, K),
        "right": (2, 2, (S, K)),
        "splice": (2, 2, JOIN),
        "swap": (2, 1, swap),
        "rotate": (2, 1, pair(b, (NOT, a))),
        "erase": (2, 1, pair(F, b)),
        "merge": (3, 1, pair(app(a, y, y, z), b)),
        "copy": (2, 1, app(S, JOIN, swap)),
        "flip": (2, 1, pair(a, app(a, (NOT, b), b))),
        "reset": (2, 1, pair(a, app(a, F, b))),
        "half": (2, 1, pair(app(a, b, F), app(a, (NOT, b), b))),
    }


def build():
    data = {}
    for name, (n, arity, term) in programs().items():
        values = (F, T) if n == 2 else tuple(abstract("xyz", v) for v in "xyz")
        points = [normalize(app(PAIR, u, v)) for u, v in product(values, repeat=2)]
        assert points == [cell(u, v) for u, v in product(values, repeat=2)]
        assert len(set(points)) == n*n
        action, counts = [], []
        for args in product(points, repeat=arity):
            start = app(term, *args)
            end = normalize(start)  # Each step is cross-checked by a second reducer.
            action.append(points.index(end))
            cur = start
            count = 0
            while cur != end:
                cur = next(next_sk(cur))
                count += 1
            counts.append(count)
        data[name] = dict(n=n, arity=arity, term=fmt(term).upper(), leaves=leaves(term),
                          coordinates=[fmt(v).upper() for v in values],
                          action=action, steps=counts)
    expected = {
        "left": [a for a, b in product(range(4), repeat=2)],
        "right": [b for a, b in product(range(4), repeat=2)],
        "splice": [a//2*2 + b%2 for a, b in product(range(4), repeat=2)],
        "swap": [0, 2, 1, 3], "rotate": [1, 3, 0, 2], "erase": [0, 1, 0, 1],
        "merge": list(gates(3)[2]), "copy": [0, 0, 3, 3], "flip": [0, 1, 3, 2],
        "reset": [0, 1, 2, 2], "half": [0, 1, 1, 2],
    }
    for name, entry in data.items():
        if entry["action"] != expected[name]:
            raise ValueError(f"{name} fails its defining action")
        entry["target"] = expected[name]
    direct, reverse, allowed = symmetries(rectangle(2, 2))
    identity = tuple(range(4))
    stricter = {
        "Idempotence": {f for f in allowed if compose(f, f) == f},
        "Involution law": {f for f in allowed if compose(f, f) == identity},
        "Homomorphism": direct,
        "Anti-homomorphism": reverse,
    }
    assert stricter["Idempotence"] == {identity}
    assert len(allowed) == 8 and len(direct) == len(reverse) == 4
    # Check the actual two displayed SK actions as generators of the whole group.
    r, s = (tuple(data[k]["action"]) for k in ("rotate", "swap"))
    powers = [identity]
    for _ in range(3):
        powers.append(compose(r, powers[-1]))
    assert compose(r, powers[-1]) == compose(s, s) == identity
    assert compose(s, compose(r, s)) == powers[-1]
    assert set(powers) | {compose(s, p) for p in powers} == allowed
    group = program_group()
    group["iterators"] = cube_costs()
    group["extensions"] = extensions()
    group["states"] = observable_states()
    group["addition"] = addition_cases()
    assert group["iterators"][0]["term"] == group["invert"]
    assert group["programs"][1] == data["rotate"]["term"]
    assert group["programs"][4] == data["swap"]["term"]
    data["swap"]["group"] = group
    data["splice"]["hidden"] = hidden_groups()
    data["splice"]["capacity"] = color_capacity()
    data["splice"]["recovery"] = recover_builder()
    data["splice"]["uniform"] = uniform_recovery()
    data["right"]["cycle"] = dict(profiles=cycle_profiles(), orders=orders(), scan=first_mark(), costs=[
        reset_cost(word) for word in ("10000000", "00010111")])
    data["right"]["cycle"]["separation"] = count_examples()
    data["right"]["cycle"]["parallel"] = parallel_examples()
    data["right"]["cycle"]["carry"] = carry_groups()
    for name in ("swap", "rotate"):
        action = tuple(data[name]["action"])
        if action not in allowed:
            raise ValueError(f"{name} fails the square symmetry requirements")
        data[name]["symmetry"] = dict(total=len(allowed), remaining={
            law: len(kept) for law, kept in stricter.items() if action not in kept
        })
    data["swap"]["fiveLaws"] = five_laws()
    data["swap"]["bundles"] = profile(2, 2)
    data["swap"]["bundles"]["reflection"] = signature(s, rectangle(2, 2))
    assert data["swap"]["bundles"]["counts"][-1] == data["swap"]["fiveLaws"]["matches"]
    models = []
    for order, f, g in examples():
        lengths, steps, _, peak = measure(order, f, g)
        def value(term, *args):
            return order.index(reduce_sk(app(term, *args), True)[0])
        action = [value(f, x, y) for x, y in product(order, repeat=2)]
        inverse = [value(g, x) for x in order]
        assert action == [0, 1, 1, 0] and inverse == [0, 1]
        models.append(dict(elements=list(map(fmt, order)), term=fmt(f), g=fmt(g),
                           leaves=lengths[2], peak=peak, steps=steps, action=action,
                           inverse=inverse))
    data["group"] = dict(arity=2, models=models, action=models[0]["action"])
    alternatives = []
    for order, _, _ in examples():
        matches, stats = narrow(constraints(order))
        f = matches[0]
        result = replay(order, f)
        assert result["action"] == [0, 1, 1, 1]
        alternatives.append(dict(elements=list(map(fmt, order)), term=fmt(f),
                                 leaves=size(f), matches=len(matches),
                                 complete=stats["complete"], **result))
    data["idem"] = dict(arity=2, models=alternatives, action=alternatives[0]["action"])
    f, points, table, steps = witness()
    data["carrier"] = dict(arity=2, elements=list(map(fmt, points)), term=fmt(f),
                           leaves=size(f), action=table, steps=steps)
    h, points, table, steps = repaired()
    data["zero"] = dict(arity=2, elements=list(map(fmt, points)), term=fmt(h),
                        leaves=size(h), action=table, steps=steps)
    variants = []
    e, a, _ = points
    for w in points:
        h, steps, count = demonstrate(w)
        j, products, external, internal = guarded(w)
        read_self = replay_product(app(h, e, (h, a)), w)
        variants.append(dict(term=fmt(h), leaves=size(h), steps=steps,
                             result=points.index(w), readSteps=count,
                             selfResult=points.index(w), selfSteps=read_self,
                             other=dict(term=fmt(j), leaves=size(j), steps=products,
                                        result=points.index(w), readSteps=external,
                                        selfResult=0, selfSteps=internal)))
    assert all(m["steps"] == variants[0]["steps"] for m in variants)
    data["reader"] = dict(arity=2, elements=list(map(fmt, points)), action=table,
                          models=variants, reader=fmt(READER), probe=fmt(PROBE))
    data["reader"]["streams"] = streams()
    data["reader"]["integers"] = integers()
    data["reader"]["quadratic"] = quadratic()
    data["reader"]["freeProducts"] = free_products()
    data["reader"]["assocProbe"] = associativity_probe()
    data["reader"]["probeGrid"] = probe_grid()
    data["reader"]["copyGrid"] = copy_grid()
    data["reader"]["directionalWords"] = directional_words()
    data["reader"]["fourCopies"] = four_copies()
    data["reader"]["infiniteGrid"] = infinite_grid()
    data["reader"]["wordPolynomials"] = word_polynomials()
    costs = [compare(p, q) for p, q in product(points, repeat=2)]
    data["partial"] = dict(arity=2, elements=list(map(fmt, points)), term=fmt(L),
                           leaves=size(L), action=[points.index(q) for p, q in product(points, repeat=2)],
                           steps=[c[0] for c in costs], shortSteps=[c[1] for c in costs])
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the tracked atlas data")
    args = parser.parse_args()
    data = build()
    js = "// Generated by python3 -B research/atlas.py --write\nconst SK_DATA = "
    js += json.dumps(data, indent=2) + ";\n"
    numbers = add_order(add_number_tests(natural_numbers()))
    numbers["choice"] = number_choice()
    numbers["parity"] = number_parity()
    numbers["flip"] = number_flip(numbers["parity"]["limit"])
    numbers["remainder"] = number_remainder()
    numbers["division"] = number_division(numbers["remainder"]["limit"],
                                          numbers["remainder"]["divisors"])
    numbers["divisibility"] = number_divisibility(numbers["remainder"]["limit"])
    numbers["blocks"] = number_blocks(numbers["divisibility"]["limit"])
    numbers["sixes"] = number_profiles()
    numbers["fives"] = number_weights()
    numbers["nested"] = number_nested()
    numbers["prefixes"] = number_prefixes()
    numbers["squares"] = squares()
    numbers["descent"] = descent()
    numbers["quarters"] = quarters()
    numbers["guard"] = guard()
    numbers["questions"] = questions()
    numbers["orders"] = square_orders()
    numbers["pell"] = square_moduli()
    numbers["stars"] = square_stars()
    numbers["rewind"] = square_rewind()
    numbers["windows"] = square_windows()
    numbers["grids"] = square_grids()
    numbers["brackets"] = square_brackets()
    numbers["ties"] = square_ties()
    numbers["primes"] = prime_readings()
    numbers["euclid"] = euclid()
    numbers["forward"] = forward_steps()
    numbers["partitions"] = partition_terms()
    numbers["permutations"] = permutation_terms()
    numbers["factoradic"] = factoradic_terms()
    numbers["fractionDigits"] = fraction_digit_terms()
    numbers["primeAddition"] = prime_addition_terms()
    numbers["forcedSums"] = forced_sum_terms()
    numbers["recoverSum"] = recover_sum_terms()
    numbers["orderedSum"] = ordered_sum_terms()
    numbers["oneSided"] = one_sided_terms()
    numbers["sharedPrimes"] = shared_prime_terms()
    numbers["commonPrimes"] = common_prime_terms()
    numbers["primeScan"] = prime_scan_terms()
    numbers["primeSplit"] = prime_split_terms()
    numbers["divisorMoments"] = divisor_moment_terms()
    numbers["stepBalance"] = step_balance_terms()
    numbers["stepRelations"] = step_relation_terms()
    numbers["divisorDegrees"] = divisor_degree_terms()
    numbers["primeEdges"] = prime_edge_terms()
    numbers["primeFamilies"] = prime_family_terms()
    numbers["necklaces"] = necklace_terms()
    numbers["pascal"] = pascal_terms()
    numbers["pascalCover"] = pascal_cover_terms()
    numbers["pascalGcd"] = pascal_gcd_terms()
    numbers["strong"] = strong_terms()
    numbers["lucasTriangle"] = lucas_triangle_terms()
    numbers["zeroReturns"] = zero_return_terms()
    numbers["diagonalHooks"] = diagonal_hook_terms()
    numbers["franklin"] = franklin_terms()
    numbers["pathParity"] = path_parity_terms()
    numbers["kummer"] = kummer_terms()
    numbers["repetends"] = repetend_terms()
    numbers["wythoff"] = wythoff_terms()
    numbers["differenceClocks"] = difference_terms()
    numbers["catalan"] = catalan_terms()
    numbers["carmichael"] = carmichael_terms()
    numbers["wilson"] = wilson_terms()
    numbers["fourSquares"] = four_square_terms()
    numbers["harmonic"] = harmonic_terms()
    numbers["integerMean"] = integer_mean_terms()
    numbers["sharedPicks"] = shared_pick_terms()
    numbers["primitiveRoots"] = primitive_root_terms()
    numbers["rootLifts"] = root_lift_terms()
    numbers["heapProbes"] = heap_probe_terms()
    numbers["rulers"] = ruler_terms()
    numbers["semigroupCarries"] = semigroup_terms()
    numbers["coreHooks"] = core_hook_terms()
    numbers["tripleProducts"] = triple_product_terms()
    numbers["prefixPaths"] = prefix_path_terms()
    numbers["fairDraws"] = fair_draw_terms()
    numbers["divisorLamps"] = divisor_lamp_terms()
    numbers["divisorChains"] = divisor_chain_terms()
    numbers["primeCutoffs"] = prime_cutoff_terms()
    numbers["pruferTrees"] = prufer_tree_terms()
    numbers["parkingFlow"] = parking_flow_terms()
    numbers["patienceRanks"] = patience_rank_terms()
    numbers["factorialZeros"] = factorial_zero_terms()
    numbers["factorialFiber"] = factorial_fiber_terms()
    numbers["perfectDivisors"] = perfect_divisor_terms()
    numbers["idempotentSplits"] = idempotent_split_terms()
    numbers["powerArrivals"] = power_arrival_terms()
    numbers["powerMeetings"] = power_meeting_terms()
    numbers["missingStep"] = missing_step_terms()
    numbers["stepNumerals"] = step_numeral_terms()
    numbers["alternatingZeros"] = alternating_zero_terms()
    numbers["eraserSpace"] = eraser_terms()
    numbers["identityWords"] = identity_word_terms()
    numbers["towerHints"] = tower_hint_terms()
    numbers["primeColors"] = prime_color_terms()
    numbers["primeStreams"] = prime_stream_terms()
    numbers["primeQuestions"] = question_terms()
    numbers["primeBranches"] = branch_terms()
    numbers["primeMemory"] = prime_memory_terms()
    numbers["primeChecksum"] = prime_checksum_terms()
    numbers["primeWitness"] = fmt(prime_witness_term).upper()
    numbers["transferLibrary"] = transfer_library_terms()
    numbers["primeBridge"] = prime_bridge_terms()
    numbers["primeAffine"] = prime_affine_terms()
    numbers["primeMonomials"] = prime_monomial_terms()
    numbers["successorLamps"] = successor_lamps_terms()
    numbers["lampMatching"] = lamp_matching_terms()
    numbers["finiteViews"] = finite_views_terms()
    numbers["unitaryLamps"] = unitary_lamps_terms()
    numbers["splitOverlaps"] = split_overlaps_terms()
    numbers["fourSplits"] = four_splits_terms()
    numbers["splitSums"] = split_sums_terms()
    numbers["splitCounts"] = split_counts_terms()
    numbers["splitResidues"] = split_residue_terms()
    numbers["splitSwitch"] = split_switch_terms()
    numbers["fourStates"] = four_state_terms()
    majority = abstract("xyz", app("x", app("y", "y", "z"), app("y", "z", "y")))
    numbers["divisorMedian"] = fmt(majority).upper()
    numbers["shortPacks"] = short_packs_terms()
    numbers["divisorGaps"] = divisor_gaps_terms()
    numbers["divisorMoves"] = divisor_moves_terms()
    numbers["primeReserve"] = prime_reserve_terms()
    numbers["pairClues"] = pair_clues_terms()
    numbers["primeSpacing"] = prime_spacing_terms()
    numbers["skChoices"] = sk_choices_terms()
    numbers["skChoices"]["analysis"] = choice_display(numbers["skChoices"]["cases"])
    numbers["gapSums"] = gap_sums_terms()
    numbers["prefixMeet"] = prefix_meet_terms()
    numbers["digitWeights"] = digit_weights_terms()
    numbers["digitNeighbors"] = digit_neighbors_terms()
    numbers["factorialTests"] = factorial_tests_terms()
    numbers["responsePeriod"] = response_period_terms()
    numbers["adaptiveProbe"] = adaptive_probe_terms()
    numbers["peakProbe"] = peak_probe_terms()
    numbers["branchRing"] = branch_ring_terms()
    numbers["treeGuards"] = tree_guards_terms()
    numbers["treePairs"] = tree_pairs_terms()
    numbers["treeCopies"] = tree_copies_terms()
    numbers["treeStates"] = tree_states_terms()
    numbers["edgeBound"] = edge_bound_terms()
    numbers["overlapWeight"] = overlap_weight_terms()
    numbers["mixedMoments"] = mixed_moments_terms()
    numbers["momentGate"] = moment_gate_terms()
    numbers["knownDegree"] = known_degree_terms()
    numbers["lostGrid"] = lost_grid_terms()
    numbers["rotationPaths"] = rotation_path_terms()
    numbers["primeSymmetry"] = symmetry_terms()
    numbers["chainTickets"] = chain_ticket_terms()
    numbers["mirrorChains"] = mirror_chain_terms()
    numbers["seamCounts"] = seam_count_terms()
    numbers["thinPalettes"] = thin_palette_terms()
    numbers["twoPalettes"] = two_palette_terms()
    numbers["uniqueSums"] = unique_sum_terms()
    numbers["primePrune"] = prime_prune_terms()
    numbers["primeCoins"] = prime_coin_terms()
    numbers["threeReciprocals"] = three_reciprocal_terms()
    numbers["sieveCutoff"] = sieve_cutoff_terms()
    numbers["sieveLimit"] = sieve_limit_terms()
    numbers["tupleExtensions"] = tuple_extension_terms()
    numbers["nestedTuples"] = nested_tuple_terms()
    numbers["sieveStates"] = sieve_state_terms()
    numbers["primeLinks"] = prime_link_terms()
    numbers["dualGoals"] = dual_goal_terms()
    numbers["linearCheck"] = linear_check_terms()
    numbers["primeCover"] = prime_cover_terms()
    numbers["primeFilter"] = prime_filter_terms()
    numbers["intervalCarries"] = interval_carry_terms()
    numbers["clockChains"] = clock_chain_terms()
    numbers["primeClocks"] = prime_clock_terms()
    numbers["adaptiveCarries"] = adaptive_carry_terms()
    numbers["carryQueries"] = carry_query_terms()
    numbers["phaseWindows"] = phase_window_terms()
    numbers["primeSteps"] = prime_step_terms()
    numbers["primeTables"] = prime_table_terms()
    numbers["goldbachWords"] = goldbach_word_terms()
    numbers["sumProbes"] = sum_probe_terms()
    numbers["wideSplits"] = wide_split_terms()
    numbers["splitSearch"] = split_search_terms()
    numbers["deepCuts"] = deep_cut_terms()
    numbers["strictMeans"] = strict_mean_terms()
    numbers["proofWords"] = proof_word_terms()
    numbers["hiddenProof"] = hidden_proof_terms()
    numbers["powerSupport"] = fmt(power_support_term).upper()
    numbers["multipleQuestions"] = multiple_question_terms()
    numbers["gcdSums"] = gcd_sum_terms()
    numbers["productStride"] = product_stride_terms()
    numbers["countingCells"] = counting_cell_terms()
    numbers["necklaceLayers"] = necklace_layer_terms()
    numbers["necklaceRoots"] = necklace_root_terms()
    numbers["proofPairs"] = proof_pair_terms()
    bits = prime_rotation_table()
    numbers["primeRotations"] = {
        key: fmt(compile_test(bits, order)).upper()
        for key,order in (("direct",((36,"turn"),)), ("short",SHORT), ("fast",FAST))
    }
    numbers["markovRoutes"] = markov_route_terms()
    numbers["cyclotomic"] = cyclotomic_terms()
    numbers["exactCovers"] = cover_terms()
    numbers["fixedDivisors"] = fixed_divisor_terms()
    numbers["permutationLifts"] = permutation_lift_terms()
    numbers["visiblePatches"] = visible_patch_terms()
    numbers["latticeArea"] = lattice_area_terms()
    numbers["degreeLists"] = degree_list_terms()
    numbers["wordRings"] = word_ring_terms()
    numbers["representatives"] = representative_terms()
    numbers["primeRun"] = prime_run_terms()
    numbers["primeMultiplier"] = multiplier_terms()
    numbers["productSum"] = product_sum_terms()
    numbers["integerComplexity"] = complexity_terms()
    numbers["greedyRatios"] = ratio_terms()
    numbers["lateLabels"] = late_label_terms()
    numbers["oppositeDivisors"] = opposite_terms()
    numbers["repunit"] = repunit_terms()
    numbers["suffix"] = suffix_terms()
    numbers["weird"] = weird_terms()
    numbers["halves"] = divisor_half_terms()
    numbers["amicable"] = amicable_term()
    numbers["gcdAssignments"] = gcd_assignment_terms()
    numbers["pascalLcm"] = pascal_lcm_terms()
    numbers["leastDivisorCounts"] = least_divisor_terms()
    numbers["sumBoxes"] = sum_box_terms()
    numbers["coinGaps"] = coin_gap_terms()
    numbers["coinPairs"] = coin_pair_terms()
    numbers["distinctProduct"] = distinct_product_terms()
    numbers["decimalTail"] = decimal_terms()
    numbers["factorialUnit"] = unit_digit_terms()
    numbers["hookLayers"] = hook_terms()
    numbers["shuffleProbe"] = shuffle_terms()
    numbers["lyndon"] = lyndon_terms()
    numbers["cyclicBoxes"] = cyclic_box_terms()
    numbers["twoReadings"] = two_reading_terms()
    numbers["distinctSquares"] = distinct_square_terms()
    numbers["productWindows"] = product_window_terms()
    numbers["forestInverse"] = forest_inverse_terms()
    numbers["triangularPairs"] = triangular_pair_terms()
    numbers["fullProducts"] = full_product_terms()
    numbers["fullMultiples"] = full_multiple_terms()
    numbers["smoothPairs"] = smooth_pair_terms()
    numbers["squareSubsets"] = square_subset_terms()
    numbers["cubeProducts"] = cube_product_terms()
    numbers["primitiveMoves"] = primitive_move_terms()
    numbers["divisorLayers"] = divisor_layer_terms()
    numbers["inverseTotients"] = inverse_totient_terms()
    numbers["trianglePaths"] = triangle_path_terms()
    numbers["heronGrid"] = heron_grid_terms()
    numbers["cyclicPlane"] = cyclic_plane_terms()
    numbers["lineSums"] = line_sum_terms()
    numbers["pairSums"] = pair_sum_terms()
    numbers["fibonacciEntry"] = fibonacci_entry_terms()
    numbers["coprimeGaps"] = coprime_gap_terms()
    numbers["coprimeGapsBase70"] = coprime_word(70)
    numbers["partitionAlphabets"] = partition_alphabet_terms()
    numbers["colexFaces"] = colex_face_terms()
    numbers["chipPath"] = chip_path_terms()
    numbers["powerTwins"] = power_twin_terms()
    numbers["windowFibers"] = window_fiber_terms()
    numbers["dominoStrips"] = domino_strip_terms()
    numbers["balanceWeights"] = balance_weight_terms()
    numbers["circleOrder"] = circle_order_terms()
    numbers["hilbertFactors"] = hilbert_factor_terms()
    numbers["clockMeet"] = clock_meet_terms()
    numbers["rationals"] = rational_terms()
    numbers["rootTwo"] = root_two_terms()
    numbers["quadratic"] = quadratic_terms()
    numbers["quadraticPrimes"] = quadratic_prime_terms()
    numbers["signed"] = signed_terms()
    numbers["surjections"] = surjection_terms()
    numbers["periods"] = period_terms()
    numbers["permutationRoots"] = permutation_root_terms()
    numbers["subtractionRoots"] = subtraction_root_terms()
    numbers["oneLaw"] = one_law_terms()
    numbers["midpoints"] = midpoint_terms()
    numbers["divisorLevels"] = level_terms()
    numbers["divisorLabels"] = divisor_label_terms()
    numbers["orderProduct"] = divisibility_product_terms()
    numbers["factorialMarks"] = factorial_mark_terms()
    numbers["abundantMarks"] = abundant_mark_terms()
    numbers["symmetricCard"] = symmetric_card_terms()
    numbers["residuePairs"] = residue_pair_terms()
    numbers["consecutiveRuns"] = consecutive_run_terms()
    numbers["coinFrontier"] = coin_frontier_terms()
    numbers["zeckendorf"] = zeckendorf_terms()
    numbers["chains"] = chain_terms()
    numbers["stepIntervals"] = interval_terms()
    numbers["divisorGenerators"] = divisor_generator_terms()
    numbers["signedPowers"] = signed_power_terms()
    numbers["schur"] = schur_terms()
    numbers["unitFractions"] = fraction_terms()
    numbers["pythagorean"] = triangle_terms()
    numbers["sigma"] = sigma_terms()
    numbers["practical"] = practical_terms()
    js += "const SK_NUMBERS = " + json.dumps(numbers, indent=2) + ";\n"
    if args.write:
        OUT.write_text(js, encoding="utf-8")
    if OUT.read_text(encoding="utf-8") != js:
        raise SystemExit("Atlas is stale. Run python3 -B research/atlas.py --write")
    print("atlas verified:", len(data), "operators,", sum(len(x["action"]) for x in data.values()), "cases")
