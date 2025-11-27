def compute_metrics(references, predictions):
    """Compute BLEU and ROUGE metrics for lists of reference strings and predicted strings."""
    try:
        # Suppress transformers warnings about missing ML frameworks
        import warnings
        warnings.filterwarnings('ignore', message='.*PyTorch.*')
        warnings.filterwarnings('ignore', message='.*TensorFlow.*')
        warnings.filterwarnings('ignore', message='.*Flax.*')
        
        from evaluate import load
        
        # BLEU (sacrebleu) expects lists of references for each prediction
        bleu = load('bleu')
        rouge = load('rouge')

        # prepare
        preds = predictions
        refs = [[r] for r in references]

        bleu_res = bleu.compute(predictions=preds, references=refs)
        rouge_res = rouge.compute(predictions=preds, references=references)

        return {'bleu': bleu_res, 'rouge': rouge_res}
        
    except Exception as e:
        # Return stubbed metrics when evaluate isn't installed or fails
        return {
            'bleu': {'score': 0.0, 'counts': [], 'totals': [], 'precisions': [], 'bp': 0.0},
            'rouge': {'rouge1': 0.0, 'rouge2': 0.0, 'rougeL': 0.0},
            'note': f'Metrics computation unavailable: {str(e)}'
        }


def format_metrics(metrics):
    return {
        'BLEU': metrics['bleu'],
        'ROUGE': metrics['rouge']
    }
