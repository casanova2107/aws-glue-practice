import sys
from awsglue.utils import getResolvedOptions

args = getResolvedOptions(sys.argv, ["JOB_NAME", "ENV", "SOURCE_BUCKET", "TARGET_BUCKET"])

print(f"Running {args['JOB_NAME']} in {args['ENV']}")
print(f"Reading from {args['SOURCE_BUCKET']} -> Writing to {args['TARGET_BUCKET']}")