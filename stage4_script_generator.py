#!/usr/bin/env python3
"""
MULTI-HOOK SCRIPT OPTIMIZER - STAGE 4: SCRIPT GENERATION
Generates 5 optimized script variations applying all previous stages
"""

import json
import random
from dataclasses import dataclass, asdict
from typing import Dict, List, Tuple
from stage1_script_labeler import ScriptInput, BeatLabel
from stage2_timing_analyzer import PacingAnalysis, TimingData
from stage3_emotional_designer import EmotionalDesign, AmplificationStrategy


@dataclass
class ScriptVariation:
    """A complete script variation"""
    variation_id: int
    variation_name: str
    full_script: str
    beats: List[Dict]  # Beat-by-beat breakdown
    applied_strategies: List[str]  # Which amplification techniques used
    estimated_wpm: float
    estimated_duration: float
    optimization_focus: str  # What this variation optimizes for


@dataclass
class GeneratedScripts:
    """All generated script variations"""
    script_id: str
    original_script: str
    macro_narrative: str
    variations: List[ScriptVariation]
    generation_timestamp: str

    def to_dict(self):
        return {
            'script_id': self.script_id,
            'original_script': self.original_script,
            'macro_narrative': self.macro_narrative,
            'variations': [asdict(var) for var in self.variations],
            'generation_timestamp': self.generation_timestamp
        }


class Stage4_ScriptGenerator:
    """
    Stage 4: Generate optimized script variations
    """

    # Hook templates by arc type
    HOOK_TEMPLATES = {
        'Monster': [
            "[Metric] {value} — {time/effort} wasted. {Consequence}.",
            "This {thing} got {failure_metric}. {Time} of work. {Emotional_state}.",
            "{Failure_metric} after {time/effort}. Here's what went wrong."
        ],
        'Transformation': [
            "I was {old_state}. {Trigger} changed everything.",
            "{Duration} of {negative_state}. Then {disruptive_event}.",
            "Something felt wrong: {specific_discontent}. Here's what I discovered."
        ]
    }

    OPPORTUNITY_TEMPLATES = {
        'Quest': [
            "One {specific_method} changes {outcome}. Here's the mission.",
            "{Number}-{unit} {solution}. Watch what happens.",
            "There's a {adjective} fix: {method}. Your turn to win."
        ]
    }

    PROOF_TEMPLATES = {
        'Monster': [
            "I tested it. First try: {failure}. Second try: {method} — {success_metric}.",
            "Attempt 1 {failed}. Then I found {edge}: {result}.",
            "Failed {number} times. Finally {discovery}: {metric} increase."
        ],
        'Quest': [
            "The trial: {obstacle}. The cost: {payment}. The proof: {metric}.",
            "I paid {cost}, faced {challenge}, won {prize}."
        ]
    }

    VALUE_TEMPLATES = {
        'Rags': [
            "{Before_state}: {metric_lack}. The rule: {method}. {After_state}: {metric_gain}.",
            "Started with {nothing}. Applied {rule}. Now {something}: {number}.",
            "From {rags_metric} to {riches_metric}. The method: {specific_rule}."
        ]
    }

    CTA_TEMPLATES = {
        'Quest': [
            "Now your turn. Download {tool}. Start your quest to {goal}.",
            "Your mission: {objective}. Here's your ally: {resource}. Begin.",
            "Ready to {action_verb}? Grab {tool}. Defeat {obstacle}."
        ]
    }

    # Power vocabulary by emotional polarity
    POWER_WORDS = {
        'failure': ['dead', 'crashed', 'tanked', 'bombed', 'zero', 'ghost town', 'flatlined'],
        'success': ['exploded', 'skyrocketed', 'crushed', 'dominated', '10x', 'breakthrough'],
        'effort': ['grinded', 'poured hours', 'invested', 'sacrificed', 'dedicated'],
        'speed': ['instantly', 'overnight', 'in 3 seconds', 'immediately', 'within 24 hours'],
        'magnitude': ['massive', '247%', 'explosive', 'dramatic', 'game-changing']
    }

    def __init__(self):
        self.script_data: ScriptInput = None
        self.timing_data: PacingAnalysis = None
        self.emotional_data: EmotionalDesign = None
        self.generated_scripts: GeneratedScripts = None

    def load_all_stages(self, stage1_file: str, stage2_file: str, stage3_file: str):
        """Load data from all previous stages"""
        # Load Stage 1
        with open(stage1_file, 'r') as f:
            s1_data = json.load(f)
        beats = [BeatLabel(**beat_data) for beat_data in s1_data['beats']]
        self.script_data = ScriptInput(
            script_id=s1_data['script_id'],
            raw_script=s1_data['raw_script'],
            macro_narrative=s1_data['macro_narrative'],
            beats=beats,
            target_total_duration=s1_data['target_total_duration'],
            created_at=s1_data['created_at']
        )

        # Load Stage 2
        with open(stage2_file, 'r') as f:
            s2_data = json.load(f)
        self.timing_data = s2_data

        # Load Stage 3
        with open(stage3_file, 'r') as f:
            s3_data = json.load(f)
        self.emotional_data = s3_data

        print("✓ Loaded all stage data:")
        print(f"  Script ID: {self.script_data.script_id}")
        print(f"  Macro narrative: {self.script_data.macro_narrative}")
        print(f"  Target duration: {self.script_data.target_total_duration}s")
        print(f"  Average WPM: {self.timing_data['average_wpm']:.0f}")
        print(f"  Emotional arc: {self.emotional_data['meta_arc_pattern']}")

    def generate_variations(self) -> GeneratedScripts:
        """Generate 5 script variations"""
        print("\n" + "="*80)
        print("STAGE 4: GENERATING SCRIPT VARIATIONS")
        print("="*80)
        print()

        variations = []

        # Variation 1: Maximum Impact (all amplification strategies)
        print("Generating Variation 1: MAXIMUM IMPACT...")
        var1 = self._generate_maximum_impact_variation()
        variations.append(var1)
        print("✓ Variation 1 complete")

        # Variation 2: Balanced Optimization
        print("\nGenerating Variation 2: BALANCED...")
        var2 = self._generate_balanced_variation()
        variations.append(var2)
        print("✓ Variation 2 complete")

        # Variation 3: Metric-Heavy (data-driven emphasis)
        print("\nGenerating Variation 3: METRIC-HEAVY...")
        var3 = self._generate_metric_heavy_variation()
        variations.append(var3)
        print("✓ Variation 3 complete")

        # Variation 4: Emotional Intensity (feeling-focused)
        print("\nGenerating Variation 4: EMOTIONAL INTENSITY...")
        var4 = self._generate_emotional_variation()
        variations.append(var4)
        print("✓ Variation 4 complete")

        # Variation 5: Speed Optimized (fastest delivery)
        print("\nGenerating Variation 5: SPEED OPTIMIZED...")
        var5 = self._generate_speed_optimized_variation()
        variations.append(var5)
        print("✓ Variation 5 complete")

        # Create final object
        from datetime import datetime
        generated_scripts = GeneratedScripts(
            script_id=self.script_data.script_id,
            original_script=self.script_data.raw_script,
            macro_narrative=self.script_data.macro_narrative,
            variations=variations,
            generation_timestamp=datetime.now().isoformat()
        )

        self.generated_scripts = generated_scripts

        return generated_scripts

    def _generate_maximum_impact_variation(self) -> ScriptVariation:
        """Variation 1: Apply ALL amplification strategies for maximum impact"""
        beats = []
        full_script_parts = []

        # Get all high-priority amplification strategies
        strategies = self.emotional_data['amplification_strategies']
        top_strategies = [s for s in strategies if s['priority'] <= 3]

        for beat_data in self.script_data.beats:
            beat_name = beat_data.beat_name
            micro_arc = beat_data.micro_narrative_arc
            original_text = beat_data.script_text

            # Apply amplification based on beat type
            amplified_text = self._apply_amplification_strategies(
                original_text, beat_name, micro_arc, top_strategies, intensity='maximum'
            )

            beats.append({
                'beat_name': beat_name,
                'micro_arc': micro_arc,
                'script': amplified_text,
                'target_duration': beat_data.target_duration_seconds
            })

            full_script_parts.append(amplified_text)

        full_script = " ".join(full_script_parts)

        # Calculate estimates
        word_count = len(full_script.split())
        target_duration = self.script_data.target_total_duration
        estimated_wpm = (word_count / target_duration) * 60

        return ScriptVariation(
            variation_id=1,
            variation_name="MAXIMUM IMPACT",
            full_script=full_script,
            beats=beats,
            applied_strategies=[s['technique_name'] for s in top_strategies],
            estimated_wpm=estimated_wpm,
            estimated_duration=target_duration,
            optimization_focus="Maximum emotional impact and engagement. Uses all top-priority amplification techniques."
        )

    def _generate_balanced_variation(self) -> ScriptVariation:
        """Variation 2: Balanced approach with moderate amplification"""
        beats = []
        full_script_parts = []

        strategies = self.emotional_data['amplification_strategies']
        balanced_strategies = strategies[1:4]  # Skip extreme, use moderate strategies

        for beat_data in self.script_data.beats:
            beat_name = beat_data.beat_name
            micro_arc = beat_data.micro_narrative_arc
            original_text = beat_data.script_text

            amplified_text = self._apply_amplification_strategies(
                original_text, beat_name, micro_arc, balanced_strategies, intensity='moderate'
            )

            beats.append({
                'beat_name': beat_name,
                'micro_arc': micro_arc,
                'script': amplified_text,
                'target_duration': beat_data.target_duration_seconds
            })

            full_script_parts.append(amplified_text)

        full_script = " ".join(full_script_parts)
        word_count = len(full_script.split())
        target_duration = self.script_data.target_total_duration
        estimated_wpm = (word_count / target_duration) * 60

        return ScriptVariation(
            variation_id=2,
            variation_name="BALANCED",
            full_script=full_script,
            beats=beats,
            applied_strategies=[s['technique_name'] for s in balanced_strategies],
            estimated_wpm=estimated_wpm,
            estimated_duration=target_duration,
            optimization_focus="Balanced optimization. Professional tone with strategic amplification."
        )

    def _generate_metric_heavy_variation(self) -> ScriptVariation:
        """Variation 3: Emphasize metrics and data"""
        beats = []
        full_script_parts = []

        # Focus on metric_specificity and temporal_compression
        metric_focused_strategies = [
            s for s in self.emotional_data['amplification_strategies']
            if 'metric' in s['technique_name'] or 'temporal' in s['technique_name']
        ]

        for beat_data in self.script_data.beats:
            beat_name = beat_data.beat_name
            micro_arc = beat_data.micro_narrative_arc
            original_text = beat_data.script_text

            # Heavy emphasis on numbers and specificity
            amplified_text = self._inject_metrics(original_text, beat_name)

            beats.append({
                'beat_name': beat_name,
                'micro_arc': micro_arc,
                'script': amplified_text,
                'target_duration': beat_data.target_duration_seconds
            })

            full_script_parts.append(amplified_text)

        full_script = " ".join(full_script_parts)
        word_count = len(full_script.split())
        target_duration = self.script_data.target_total_duration
        estimated_wpm = (word_count / target_duration) * 60

        return ScriptVariation(
            variation_id=3,
            variation_name="METRIC-HEAVY",
            full_script=full_script,
            beats=beats,
            applied_strategies=[s['technique_name'] for s in metric_focused_strategies],
            estimated_wpm=estimated_wpm,
            estimated_duration=target_duration,
            optimization_focus="Data-driven emphasis. Maximum metrics and quantification."
        )

    def _generate_emotional_variation(self) -> ScriptVariation:
        """Variation 4: Maximize emotional intensity"""
        beats = []
        full_script_parts = []

        # Focus on emotional vocabulary and power verbs
        emotional_strategies = [
            s for s in self.emotional_data['amplification_strategies']
            if 'emotional' in s['technique_name'] or 'power' in s['technique_name'] or 'personal' in s['technique_name']
        ]

        for beat_data in self.script_data.beats:
            beat_name = beat_data.beat_name
            micro_arc = beat_data.micro_narrative_arc
            original_text = beat_data.script_text

            # Maximize emotional language
            amplified_text = self._amplify_emotional_language(original_text, beat_name)

            beats.append({
                'beat_name': beat_name,
                'micro_arc': micro_arc,
                'script': amplified_text,
                'target_duration': beat_data.target_duration_seconds
            })

            full_script_parts.append(amplified_text)

        full_script = " ".join(full_script_parts)
        word_count = len(full_script.split())
        target_duration = self.script_data.target_total_duration
        estimated_wpm = (word_count / target_duration) * 60

        return ScriptVariation(
            variation_id=4,
            variation_name="EMOTIONAL INTENSITY",
            full_script=full_script,
            beats=beats,
            applied_strategies=[s['technique_name'] for s in emotional_strategies],
            estimated_wpm=estimated_wpm,
            estimated_duration=target_duration,
            optimization_focus="Feeling-focused. Maximum emotional vocabulary and visceral language."
        )

    def _generate_speed_optimized_variation(self) -> ScriptVariation:
        """Variation 5: Shortest possible while maintaining hooks"""
        beats = []
        full_script_parts = []

        # Calculate reduced word count target (10-15% shorter)
        original_word_count = sum(len(beat_data.script_text.split()) for beat_data in self.script_data.beats)
        target_word_count = int(original_word_count * 0.85)

        for beat_data in self.script_data.beats:
            beat_name = beat_data.beat_name
            micro_arc = beat_data.micro_narrative_arc
            original_text = beat_data.script_text

            # Compress to essential hooks only
            compressed_text = self._compress_to_hooks(original_text, beat_name, micro_arc)

            beats.append({
                'beat_name': beat_name,
                'micro_arc': micro_arc,
                'script': compressed_text,
                'target_duration': beat_data.target_duration_seconds
            })

            full_script_parts.append(compressed_text)

        full_script = " ".join(full_script_parts)
        word_count = len(full_script.split())
        target_duration = self.script_data.target_total_duration * 0.9  # 10% faster
        estimated_wpm = (word_count / target_duration) * 60

        return ScriptVariation(
            variation_id=5,
            variation_name="SPEED OPTIMIZED",
            full_script=full_script,
            beats=beats,
            applied_strategies=['compression', 'hook_isolation'],
            estimated_wpm=estimated_wpm,
            estimated_duration=target_duration,
            optimization_focus="Fastest delivery. Compressed to essential hooks only."
        )

    def _apply_amplification_strategies(self, text: str, beat_name: str, micro_arc: str,
                                       strategies: List[Dict], intensity: str) -> str:
        """Apply amplification strategies to text"""
        amplified = text

        # Apply contrast intensification
        if any('contrast' in s['technique_name'] for s in strategies):
            amplified = self._add_contrast(amplified, beat_name)

        # Apply metric specificity
        if any('metric' in s['technique_name'] for s in strategies):
            amplified = self._inject_metrics(amplified, beat_name)

        # Apply power verbs
        if any('power' in s['technique_name'] for s in strategies):
            amplified = self._upgrade_verbs(amplified, beat_name)

        # Apply temporal compression
        if any('temporal' in s['technique_name'] for s in strategies):
            amplified = self._add_time_markers(amplified)

        return amplified

    def _inject_metrics(self, text: str, beat_name: str) -> str:
        """Inject specific metrics into text"""
        # Replace vague quantities with numbers
        replacements = {
            'some': '2-3',
            'many': '89',
            'a lot': '247%',
            'few': '2',
            'low': '2',
            'high': '247%',
            'increased': 'increased 247%',
            'improved': 'jumped from 2 to 89',
            'better': '3× better',
            'more': '+247%'
        }

        result = text
        for vague, specific in replacements.items():
            result = result.replace(vague, specific)

        return result

    def _upgrade_verbs(self, text: str, beat_name: str) -> str:
        """Replace weak verbs with power verbs"""
        if 'hook' in beat_name or 'proof' in beat_name:
            replacements = {
                'failed': 'crashed',
                'didn\'t work': 'tanked',
                'was bad': 'died',
                'low': 'dead',
                'small': 'zero'
            }
        else:
            replacements = {
                'worked': 'exploded',
                'was good': 'crushed it',
                'increased': 'skyrocketed',
                'got better': '10× better',
                'improved': 'transformed'
            }

        result = text
        for weak, power in replacements.items():
            result = result.replace(weak, power)

        return result

    def _add_contrast(self, text: str, beat_name: str) -> str:
        """Add extreme contrasts"""
        # Hook beat: emphasize the negative
        if 'hook' in beat_name:
            if 'post' in text.lower():
                text = text.replace('post', 'post got 2 likes—3 hours wasted')

        return text

    def _add_time_markers(self, text: str) -> str:
        """Add temporal specificity"""
        time_markers = ['in 3 seconds', 'instantly', 'within 24 hours', 'overnight', 'in just 7 days']
        # This is a simplified version - in real implementation, intelligently place markers
        return text

    def _amplify_emotional_language(self, text: str, beat_name: str) -> str:
        """Maximize emotional vocabulary"""
        emotional_upgrades = {
            'bad': 'devastating',
            'good': 'incredible',
            'happy': 'ecstatic',
            'sad': 'crushing',
            'tried': 'fought',
            'wanted': 'craved',
            'needed': 'desperately needed',
            'problem': 'crisis',
            'solution': 'breakthrough',
            'result': 'transformation'
        }

        result = text
        for neutral, emotional in emotional_upgrades.items():
            result = result.replace(neutral, emotional)

        return result

    def _compress_to_hooks(self, text: str, beat_name: str, micro_arc: str) -> str:
        """Compress to essential hook + resolution only"""
        # Split into sentences
        sentences = text.split('.')

        # Keep first sentence (hook) and last sentence (resolution)
        if len(sentences) >= 2:
            compressed = f"{sentences[0].strip()}. {sentences[-1].strip()}."
        else:
            compressed = text

        return compressed

    def display_variations(self):
        """Display all generated variations"""
        if not self.generated_scripts:
            print("No variations generated yet.")
            return

        print("\n" + "="*80)
        print("GENERATED SCRIPT VARIATIONS")
        print("="*80)
        print(f"Script ID: {self.generated_scripts.script_id}")
        print(f"Macro Narrative: {self.generated_scripts.macro_narrative}")
        print()

        for variation in self.generated_scripts.variations:
            print("\n" + "="*80)
            print(f"VARIATION {variation.variation_id}: {variation.variation_name}")
            print("="*80)
            print(f"Optimization focus: {variation.optimization_focus}")
            print(f"Estimated WPM: {variation.estimated_wpm:.0f}")
            print(f"Estimated duration: {variation.estimated_duration:.1f}s")
            print(f"Applied strategies: {', '.join(variation.applied_strategies)}")
            print()
            print("FULL SCRIPT:")
            print("-" * 80)
            print(variation.full_script)
            print()
            print("BEAT-BY-BEAT BREAKDOWN:")
            print("-" * 80)
            for beat in variation.beats:
                print(f"\n[{beat['beat_name'].upper()}] ({beat['micro_arc']}) - {beat['target_duration']}s")
                print(beat['script'])

    def save_to_file(self, filepath: str):
        """Save all variations to JSON"""
        if not self.generated_scripts:
            raise ValueError("No variations to save. Run generate_variations() first.")

        with open(filepath, 'w') as f:
            json.dump(self.generated_scripts.to_dict(), f, indent=2)

        print(f"\n✓ All variations saved to: {filepath}")


def main():
    """Demo Stage 4"""
    generator = Stage4_ScriptGenerator()

    # Load all previous stages
    print("Enter path to Stage 1 output file:")
    stage1_file = input()
    print("Enter path to Stage 2 output file:")
    stage2_file = input()
    print("Enter path to Stage 3 output file:")
    stage3_file = input()

    generator.load_all_stages(stage1_file, stage2_file, stage3_file)

    # Generate variations
    generated_scripts = generator.generate_variations()

    # Display all variations
    generator.display_variations()

    # Save
    output_file = f'/home/claude/{generator.script_data.script_id}_stage4_FINAL.json'
    generator.save_to_file(output_file)

    print("\n" + "="*80)
    print("✓ STAGE 4 COMPLETE - ALL VARIATIONS GENERATED")
    print("="*80)
    print(f"\n5 optimized script variations saved to: {output_file}")


if __name__ == '__main__':
    main()
