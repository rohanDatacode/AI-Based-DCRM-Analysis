const { PrismaClient } = require('./src/generated/prisma');

const prisma = new PrismaClient();

async function main() {
    const stationId = 'STN-1234';
    const plainPassword = 'password';

    console.log(`Checking if user ${stationId} exists...`);

    const existing = await prisma.station.findUnique({
        where: { id: stationId },
    });

    if (existing) {
        console.log(`User ${stationId} exists. Updating password...`);
        await prisma.station.update({
            where: { id: stationId },
            data: { password: plainPassword },
        });
        console.log('Password updated to:', plainPassword);
    } else {
        console.log(`Creating user ${stationId}...`);
        await prisma.station.create({
            data: {
                id: stationId,
                name: 'Local Test Station',
                password: plainPassword,
                role: 'engineer',
            },
        });
        console.log('User created with password:', plainPassword);
    }
}

main()
    .catch((e) => {
        console.error(e);
        process.exit(1);
    })
    .finally(async () => {
        await prisma.$disconnect();
    });
