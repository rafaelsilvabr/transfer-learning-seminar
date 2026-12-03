"""Optional local audit: reload actual weights and reproduce archived predictions."""
import argparse,hashlib,json,os
from pathlib import Path


def audit(run):
    import yaml
    run=Path(run);config=yaml.safe_load((run/'config.yaml').read_text(encoding='utf-8'))
    os.environ['TF_CPP_MIN_LOG_LEVEL']='2'
    os.environ['TF_DETERMINISTIC_OPS']='1'
    import numpy as np,pandas as pd,tensorflow as tf
    from src.models import build_model
    from src.dataset import make_dataset
    tf.config.threading.set_inter_op_parallelism_threads(config.get('threads',4))
    tf.config.threading.set_intra_op_parallelism_threads(config.get('threads',4))
    manifest=pd.read_csv(run/'split_manifest.csv')
    dataset=make_dataset(manifest,Path(config['data']['directory'])/'cats_and_dogs_filtered',
                         'test',config['model']['image_size'],config['training']['batch_size'],config['seed'])
    report=[]
    for row in json.loads((run/'metrics/summary.json').read_text(encoding='utf-8')):
        tf.keras.utils.set_random_seed(config['seed'])
        model,base=build_model(config,pretrained=False)
        checkpoint=run/f'checkpoints/{row["experiment"]}.weights.h5'
        assert hashlib.sha256(checkpoint.read_bytes()).hexdigest()==row['checkpoint_sha256']
        model.load_weights(checkpoint)
        actual=np.concatenate([model(x,training=False).numpy().reshape(-1) for x,_ in dataset])
        recorded=pd.read_csv(run/f'metrics/{row["experiment"]}_predictions.csv').p_dog.to_numpy()
        np.testing.assert_allclose(actual,recorded,rtol=0,atol=1e-7)
        report.append({'experiment':row['experiment'],'checkpoint_sha256':row['checkpoint_sha256'],
            'n':len(actual),'min_probability':float(actual.min()),'max_probability':float(actual.max()),
            'distinct_probabilities':len(np.unique(actual)),
            'max_absolute_prediction_error':float(np.max(np.abs(actual-recorded)))})
        del model,base;tf.keras.backend.clear_session()
    result={'status':'passed','evaluation_training_mode':False,'absolute_tolerance':1e-7,'models':report}
    (run/'metrics/trained_weights_audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--run',required=True)
    audit(parser.parse_args().run)
